from __future__ import annotations

import sys
from pathlib import Path

# Ensure the parent directory (project root) is on sys.path so that
# "gdrive_blog_agent" is importable when running:  streamlit run gdrive_blog_agent/frontend.py
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import json
import re
import zipfile
from datetime import date
from io import BytesIO
from typing import Any, Dict, List, Iterator, Optional, Tuple

import pandas as pd
import streamlit as st

from gdrive_blog_agent import config
from gdrive_blog_agent.backend import app
from gdrive_blog_agent.gdrive_client import ingest_uploaded_files


# ============================================================
# Helpers
# ============================================================

def safe_slug(title: str) -> str:
    s = title.strip().lower()
    s = re.sub(r"[^a-z0-9 _-]+", "", s)
    s = re.sub(r"\s+", "_", s).strip("_")
    return s or "blog"


def parse_folder_id(raw: str) -> str:
    """Extract a Google Drive folder ID from a URL or raw ID string."""
    raw = raw.strip()
    # Match: https://drive.google.com/drive/folders/<ID>?...
    m = re.search(r"drive/folders/([a-zA-Z0-9_-]+)", raw)
    if m:
        return m.group(1)
    # Match: https://drive.google.com/open?id=<ID> or ?id=<ID>
    m = re.search(r"[?&]id=([a-zA-Z0-9_-]+)", raw)
    if m:
        return m.group(1)
    # Assume raw ID if no URL pattern found
    return raw


def bundle_zip(md_text: str, md_filename: str, images_dir: Path) -> bytes:
    buf = BytesIO()
    with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as z:
        z.writestr(md_filename, md_text.encode("utf-8"))
        if images_dir.exists() and images_dir.is_dir():
            for p in images_dir.rglob("*"):
                if p.is_file():
                    z.write(p, arcname=str(p))
    return buf.getvalue()


def try_stream(graph_app, inputs: Dict[str, Any]) -> Iterator[Tuple[str, Any]]:
    """Stream graph progress and return final state without double-invoking."""
    # Use values mode: each step yields the full state, last step is the final state
    last_state = None
    try:
        for step in graph_app.stream(inputs, stream_mode="values"):
            yield ("values", step)
            last_state = step
        if last_state is not None:
            yield ("final", last_state)
        return
    except Exception as e:
        yield ("error", str(e))
        return

    # Fallback: invoke directly (only reached if stream not supported)
    try:
        out = graph_app.invoke(inputs)
        yield ("final", out)
    except Exception as e:
        yield ("error", str(e))


def extract_latest_state(current_state: Dict[str, Any], step_payload: Any) -> Dict[str, Any]:
    if isinstance(step_payload, dict):
        if len(step_payload) == 1 and isinstance(next(iter(step_payload.values())), dict):
            inner = next(iter(step_payload.values()))
            current_state.update(inner)
        else:
            current_state.update(step_payload)
    return current_state


# ============================================================
# Markdown renderer with local image support
# ============================================================

_MD_IMG_RE = re.compile(r"!\[(?P<alt>[^\]]*)\]\((?P<src>[^)]+)\)")
_CAPTION_LINE_RE = re.compile(r"^\*(?P<cap>.+)\*$")


def _resolve_image_path(src: str, base_dir: Optional[Path] = None) -> Path:
    src = src.strip().lstrip("./")
    if base_dir:
        return (base_dir / src).resolve()
    return Path(src).resolve()


def render_markdown_with_local_images(md: str, base_dir: Optional[Path] = None):
    matches = list(_MD_IMG_RE.finditer(md))
    if not matches:
        st.markdown(md, unsafe_allow_html=False)
        return

    parts: List[Tuple[str, str]] = []
    last = 0
    for m in matches:
        before = md[last:m.start()]
        if before:
            parts.append(("md", before))
        alt = (m.group("alt") or "").strip()
        src = (m.group("src") or "").strip()
        parts.append(("img", f"{alt}|||{src}"))
        last = m.end()

    tail = md[last:]
    if tail:
        parts.append(("md", tail))

    i = 0
    while i < len(parts):
        kind, payload = parts[i]

        if kind == "md":
            st.markdown(payload, unsafe_allow_html=False)
            i += 1
            continue

        alt, src = payload.split("|||", 1)

        caption = None
        if i + 1 < len(parts) and parts[i + 1][0] == "md":
            nxt = parts[i + 1][1].lstrip()
            if nxt.strip():
                first_line = nxt.splitlines()[0].strip()
                mcap = _CAPTION_LINE_RE.match(first_line)
                if mcap:
                    caption = mcap.group("cap").strip()
                    rest = "\n".join(nxt.splitlines()[1:])
                    parts[i + 1] = ("md", rest)

        if src.startswith("http://") or src.startswith("https://"):
            st.image(src, caption=caption or (alt or None), use_container_width=True)
        else:
            img_path = _resolve_image_path(src, base_dir)
            if img_path.exists():
                st.image(str(img_path), caption=caption or (alt or None), use_container_width=True)
            else:
                st.warning(f"Image not found: `{src}` (looked for `{img_path}`)")

        i += 1


def extract_title_from_md(md: str, fallback: str) -> str:
    for line in md.splitlines():
        if line.startswith("# "):
            t = line[2:].strip()
            return t or fallback
    return fallback


def list_past_runs() -> List[Dict[str, Any]]:
    """List past blog runs from the output directory."""
    output_dir = config.OUTPUT_DIR
    if not output_dir.exists():
        return []
    runs = []
    for d in sorted(output_dir.iterdir(), reverse=True):
        if not d.is_dir() or d.name == "images":
            continue
        md_files = list(d.glob("*.md"))
        if not md_files:
            continue
        md_path = md_files[0]
        md_text = md_path.read_text(encoding="utf-8", errors="replace")
        title = extract_title_from_md(md_text, d.name)
        # Extract date from folder name (YYYYMMDD_HHMMSS_...)
        date_str = d.name[:15] if len(d.name) >= 15 else d.name
        runs.append({
            "dir": d,
            "md_path": md_path,
            "md_text": md_text,
            "title": title,
            "date_str": date_str,
        })
    return runs


# ============================================================
# Streamlit UI
# ============================================================

_SUPPORTED_UPLOAD_TYPES = ["txt", "md", "rst", "pdf", "csv", "tsv", "json", "yaml", "yml"]

st.set_page_config(page_title="Google Drive Blog Agent", layout="wide")
st.title("Google Drive Blog Agent")

# --- Sidebar ---
with st.sidebar:
    st.header("Generate Blog")

    # --- Source type selector ---
    source_type = st.radio(
        "Input source",
        options=["gdrive", "local", "upload"],
        format_func=lambda x: {
            "gdrive": "Google Drive folder",
            "local":  "Local folder",
            "upload": "Upload files",
        }[x],
        horizontal=True,
    )

    folder_id = ""
    uploaded_drive_files: list[dict] = []

    if source_type == "gdrive":
        # Auth status
        token_path = config.GDRIVE_TOKEN_FILE
        if token_path.exists():
            st.success("Google Drive: authenticated")
        else:
            st.warning("Not authenticated — will prompt on first run")
        folder_input = st.text_input(
            "Folder ID or URL",
            value=config.DEFAULT_SOURCE_FOLDER_ID,
        )
        folder_id = parse_folder_id(folder_input)

    elif source_type == "local":
        local_path = st.text_input(
            "Local folder path",
            placeholder="/home/user/my-notes",
        )
        folder_id = local_path.strip()
        if folder_id and not Path(folder_id).is_dir():
            st.warning(f"Folder not found: `{folder_id}`")

    else:  # upload
        st.caption(f"Supported: {', '.join('.' + e for e in _SUPPORTED_UPLOAD_TYPES)}")
        upload_files = st.file_uploader(
            "Choose files",
            accept_multiple_files=True,
            type=_SUPPORTED_UPLOAD_TYPES,
        )
        if upload_files:
            st.caption(f"{len(upload_files)} file(s) selected")
            uploaded_drive_files = [f.model_dump() for f in ingest_uploaded_files(upload_files)]

    st.divider()
    user_prompt = st.text_area(
        "Instructions (optional)",
        placeholder=(
            "e.g. Write in a casual tone for beginner developers. "
            "Include code examples. Use minimalist diagrams for images."
        ),
        height=120,
    )

    as_of = st.date_input("As-of date", value=date.today())
    run_btn = st.button("Generate Blog", type="primary")

    # Config validation
    errors = config.validate_config()
    if errors:
        for err in errors:
            st.error(err)

    # Previous blogs
    st.divider()
    st.subheader("Previous Blogs")
    past_runs = list_past_runs()
    if not past_runs:
        st.caption("No previous blogs found.")
    else:
        labels = [f"{r['title']}  ·  {r['date_str']}" for r in past_runs]
        selected_idx = st.selectbox(
            "Select a blog to view",
            range(len(labels)),
            format_func=lambda i: labels[i],
        )
        if st.button("View selected blog"):
            selected_run = past_runs[selected_idx]
            st.session_state["view_past_run"] = selected_run


# Storage for latest run
if "last_out" not in st.session_state:
    st.session_state["last_out"] = None

# Layout
tab_ingest, tab_plan, tab_evidence, tab_preview, tab_images, tab_logs = st.tabs(
    ["Ingested Files", "Plan", "Evidence", "Markdown Preview", "Images", "Logs"]
)

logs: List[str] = []


def log(msg: str):
    logs.append(msg)


# --- Run the graph ---
if run_btn:
    # Validate source inputs
    if source_type == "upload" and not uploaded_drive_files:
        st.warning("Please upload at least one file.")
        st.stop()
    if source_type in ("gdrive", "local") and not folder_id:
        st.warning("Please enter a folder path/URL.")
        st.stop()

    if errors:
        st.error("Fix configuration errors before running.")
        st.stop()

    inputs: Dict[str, Any] = {
        "folder_id": folder_id,
        "source_type": source_type,
        "user_prompt": user_prompt.strip(),
        # For upload source, pre-populate drive_files; otherwise ingest node fills it
        "drive_files": uploaded_drive_files if source_type == "upload" else [],
        "ingest_summary": "",
        "blog_topic": "",
        "key_themes": [],
        "needs_research": False,
        "research_queries": [],
        "evidence": [],
        "mode": "drive_only",
        "plan": None,
        "as_of": as_of.isoformat(),
        "sections": [],
        "merged_md": "",
        "md_with_placeholders": "",
        "image_specs": [],
        "run_output_dir": "",
        "final": "",
        "drive_output_folder_id": "",
        "drive_output_url": "",
    }

    status = st.status("Running graph...", expanded=True)
    progress_area = st.empty()

    current_state: Dict[str, Any] = {}
    last_node = None

    for kind, payload in try_stream(app, inputs):
        if kind in ("updates", "values"):
            # "values" mode: payload is full state; detect changed keys for progress display
            if kind == "values" and isinstance(payload, dict):
                new_keys = {k for k, v in payload.items() if v != current_state.get(k)}
                meaningful = [k for k in new_keys if k not in ("folder_id", "as_of", "sections")]
                if meaningful and meaningful != [last_node]:
                    status.write(f"Completed: `{'`, `'.join(meaningful)}`")
                    last_node = str(meaningful)

            # "updates" mode: payload is {"node_name": {updates}}
            if kind == "updates":
                node_name = None
                if isinstance(payload, dict) and len(payload) == 1 and isinstance(next(iter(payload.values())), dict):
                    node_name = next(iter(payload.keys()))
                if node_name and node_name != last_node:
                    status.write(f"Node: `{node_name}`")
                    last_node = node_name

            current_state = extract_latest_state(current_state, payload)

            summary = {
                "mode": current_state.get("mode"),
                "needs_research": current_state.get("needs_research"),
                "blog_topic": current_state.get("blog_topic", ""),
                "key_themes": current_state.get("key_themes", []),
                "files_ingested": len(current_state.get("drive_files", [])),
                "evidence_count": len(current_state.get("evidence", []) or []),
                "tasks": len((current_state.get("plan") or {}).get("tasks", [])) if isinstance(current_state.get("plan"), dict) else None,
                "images": len(current_state.get("image_specs", []) or []),
                "sections_done": len(current_state.get("sections", []) or []),
            }
            progress_area.json(summary)
            log(f"[{kind}] {json.dumps(payload, default=str)[:1200]}")

        elif kind == "final":
            out = payload
            st.session_state["last_out"] = out
            status.update(label="Done", state="complete", expanded=False)
            log("[final] received final state")

        elif kind == "error":
            status.update(label="Failed", state="error", expanded=True)
            st.error(f"Graph execution failed: {payload}")
            log(f"[error] {payload}")


# --- Render last result ---
out = st.session_state.get("last_out")
if out:
    # --- Ingested Files tab ---
    with tab_ingest:
        st.subheader("Ingested Files")
        drive_files = out.get("drive_files") or []
        if not drive_files:
            st.info("No files ingested.")
        else:
            df = pd.DataFrame([
                {
                    "name": f.get("name", ""),
                    "type": f.get("file_type", ""),
                    "chars": len(f.get("content", "")),
                    "error": f.get("error", "") or "",
                }
                for f in drive_files
            ])
            st.dataframe(df, use_container_width=True, hide_index=True)

            with st.expander("Raw content preview"):
                for f in drive_files:
                    st.markdown(f"**{f.get('name', '')}** ({f.get('file_type', '')})")
                    content = f.get("content", "")
                    st.text(content[:500] + ("..." if len(content) > 500 else ""))

    # --- Plan tab ---
    with tab_plan:
        st.subheader("Plan")
        plan_obj = out.get("plan")
        if not plan_obj:
            st.info("No plan found in output.")
        else:
            if hasattr(plan_obj, "model_dump"):
                plan_dict = plan_obj.model_dump()
            elif isinstance(plan_obj, dict):
                plan_dict = plan_obj
            else:
                plan_dict = json.loads(json.dumps(plan_obj, default=str))

            st.write("**Title:**", plan_dict.get("blog_title"))
            cols = st.columns(3)
            cols[0].write("**Audience:** " + str(plan_dict.get("audience")))
            cols[1].write("**Tone:** " + str(plan_dict.get("tone")))
            cols[2].write("**Blog kind:** " + str(plan_dict.get("blog_kind", "")))

            tasks = plan_dict.get("tasks", [])
            if tasks:
                df = pd.DataFrame([
                    {
                        "id": t.get("id"),
                        "title": t.get("title"),
                        "target_words": t.get("target_words"),
                        "requires_research": t.get("requires_research"),
                        "requires_citations": t.get("requires_citations"),
                        "requires_code": t.get("requires_code"),
                        "tags": ", ".join(t.get("tags") or []),
                    }
                    for t in tasks
                ]).sort_values("id")
                st.dataframe(df, use_container_width=True, hide_index=True)

                with st.expander("Task details"):
                    st.json(tasks)

    # --- Evidence tab ---
    with tab_evidence:
        st.subheader("Evidence")
        evidence = out.get("evidence") or []
        if not evidence:
            st.info("No evidence returned (drive_only mode or no Tavily key).")
        else:
            rows = []
            for e in evidence:
                if hasattr(e, "model_dump"):
                    e = e.model_dump()
                rows.append({
                    "title": e.get("title"),
                    "published_at": e.get("published_at"),
                    "source": e.get("source"),
                    "url": e.get("url"),
                })
            st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

    # --- Preview tab ---
    with tab_preview:
        st.subheader("Markdown Preview")

        # Show Drive upload status
        drive_url = out.get("drive_output_url", "")
        if drive_url and not drive_url.startswith("Upload failed"):
            st.success(f"Uploaded to Google Drive: [{drive_url}]({drive_url})")
        elif drive_url and drive_url.startswith("Upload failed"):
            st.warning(drive_url)

        # Show local output path
        run_dir = out.get("run_output_dir", "")
        if run_dir:
            st.caption(f"Local output: `{run_dir}`")

        final_md = out.get("final") or ""
        if not final_md:
            st.warning("No final markdown found.")
        else:
            render_markdown_with_local_images(final_md, base_dir=Path(run_dir) if run_dir else None)

            plan_obj = out.get("plan")
            if hasattr(plan_obj, "blog_title"):
                blog_title = plan_obj.blog_title
            elif isinstance(plan_obj, dict):
                blog_title = plan_obj.get("blog_title", "blog")
            else:
                blog_title = extract_title_from_md(final_md, "blog")

            md_filename = f"{safe_slug(blog_title)}.md"
            st.download_button(
                "Download Markdown",
                data=final_md.encode("utf-8"),
                file_name=md_filename,
                mime="text/markdown",
            )

            # Use run-specific images dir for bundle
            run_images = Path(run_dir) / "images" if run_dir else config.IMAGES_DIR
            bundle = bundle_zip(final_md, md_filename, run_images)
            st.download_button(
                "Download Bundle (MD + images)",
                data=bundle,
                file_name=f"{safe_slug(blog_title)}_bundle.zip",
                mime="application/zip",
            )

    # --- Images tab ---
    with tab_images:
        st.subheader("Images")
        specs = out.get("image_specs") or []
        run_dir = out.get("run_output_dir", "")
        images_dir = Path(run_dir) / "images" if run_dir else config.IMAGES_DIR

        if not specs and not images_dir.exists():
            st.info("No images generated for this blog.")
        else:
            if specs:
                st.write("**Image plan:**")
                st.json(specs)

            if images_dir.exists():
                files = [p for p in images_dir.iterdir() if p.is_file()]
                if not files:
                    st.warning("images/ exists but is empty.")
                else:
                    for p in sorted(files):
                        st.image(str(p), caption=p.name, use_container_width=True)

    # --- Logs tab ---
    with tab_logs:
        st.subheader("Logs")
        if "logs" not in st.session_state:
            st.session_state["logs"] = []
        if logs:
            st.session_state["logs"].extend(logs)
        st.text_area("Event log", value="\n\n".join(st.session_state["logs"][-80:]), height=520)
else:
    st.info("Enter a Google Drive folder ID and click **Generate Blog**.")

# --- Render selected past blog (from sidebar) ---
past_run = st.session_state.get("view_past_run")
if past_run and not out:
    col_title, col_close = st.columns([0.93, 0.07])
    with col_title:
        st.subheader(f"Previous Blog: {past_run['title']}")
    with col_close:
        if st.button("\u2715", key="close_past_blog", help="Close preview"):
            del st.session_state["view_past_run"]
            st.rerun()
    st.caption(f"Output folder: `{past_run['dir']}`")
    render_markdown_with_local_images(past_run["md_text"], base_dir=past_run["dir"])

    md_filename = past_run["md_path"].name
    col1, col2 = st.columns(2)
    with col1:
        st.download_button(
            "Download Markdown",
            data=past_run["md_text"].encode("utf-8"),
            file_name=md_filename,
            mime="text/markdown",
            key="history_download_md",
        )
    with col2:
        images_dir = past_run["dir"] / "images"
        if images_dir.exists():
            bundle = bundle_zip(past_run["md_text"], md_filename, images_dir)
            st.download_button(
                "Download Bundle (MD + images)",
                data=bundle,
                file_name=md_filename.replace(".md", "_bundle.zip"),
                mime="application/zip",
                key="history_download_zip",
            )
