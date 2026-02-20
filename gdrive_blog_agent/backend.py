from __future__ import annotations

import operator
import os
import re
from datetime import date, timedelta
from pathlib import Path
from typing import TypedDict, List, Optional, Annotated

from langgraph.graph import StateGraph, START, END
from langgraph.types import Send

from langchain_core.messages import SystemMessage, HumanMessage

from gdrive_blog_agent import config
from gdrive_blog_agent.schemas import (
    Task, Plan, EvidenceItem, EvidencePack,
    ImageSpec, GlobalImagePlan,
    DriveFile, ContentAnalysis,
)
from gdrive_blog_agent.gdrive_client import (
    fetch_folder_contents,
    fetch_local_folder_contents,
    upload_folder_to_drive,
)


# ============================================================
# LLM factory — supports both OpenAI and Gemini
# ============================================================

def _build_llm():
    if config.LLM_PROVIDER == "gemini":
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=config.GEMINI_MODEL,
            google_api_key=config.GOOGLE_API_KEY,
        )
    else:
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(model=config.OPENAI_MODEL)


# ============================================================
# State
# ============================================================

class State(TypedDict):
    folder_id: str          # Drive folder ID, local path, or "" for upload
    source_type: str        # "gdrive" | "local" | "upload"
    user_prompt: str        # Optional free-text instructions from the user

    # Drive ingest
    drive_files: List[dict]
    ingest_summary: str

    # Content analysis
    blog_topic: str
    key_themes: List[str]
    needs_research: bool
    research_queries: List[str]

    # Research
    evidence: List[EvidenceItem]
    mode: str  # "drive_only" or "drive_plus_research"

    # Planning
    plan: Optional[Plan]

    # Workers
    as_of: str
    sections: Annotated[List[tuple[int, str]], operator.add]

    # Reducer / images
    merged_md: str
    md_with_placeholders: str
    image_specs: List[dict]

    # Output
    run_output_dir: str  # local path for this run's output subfolder
    final: str
    drive_output_folder_id: str  # Drive folder ID where output was uploaded
    drive_output_url: str  # shareable Drive URL


# ============================================================
# LLM
# ============================================================

llm = _build_llm()


# ============================================================
# Node 1: Drive Ingest
# ============================================================

def drive_ingest(state: State) -> dict:
    """Fetch and parse all files from the specified source (Drive, local, or pre-uploaded)."""
    source_type = state.get("source_type", "gdrive")

    if source_type == "upload":
        # Files were pre-populated by the frontend; just compute the summary.
        files = [DriveFile(**f) for f in state.get("drive_files", [])]
    elif source_type == "local":
        files = fetch_local_folder_contents(state["folder_id"])
    else:  # "gdrive"
        files = fetch_folder_contents(state["folder_id"])

    summaries = []
    for f in files:
        status = f"({len(f.content)} chars)" if not f.error else f"(ERROR: {f.error})"
        summaries.append(f"- {f.name} [{f.file_type.value}] {status}")

    ingest_summary = f"Fetched {len(files)} files:\n" + "\n".join(summaries)

    return {
        "drive_files": [f.model_dump() for f in files],
        "ingest_summary": ingest_summary,
    }


# ============================================================
# Node 2: Content Analyzer
# ============================================================

CONTENT_ANALYZER_SYSTEM = """You are a content strategist analyzing raw source materials
for a company blog post.

You will receive the contents of files from a Google Drive folder. These are raw notes,
drafts, data, or reference material -- NOT a finished blog.

Your job:
1. Identify the core topic and key themes across all source files.
2. Suggest a blog title and target audience.
3. Decide if supplemental web research would improve the blog:
   - needs_research=True if the sources reference things that need current data,
     external context, or verification.
   - needs_research=False if the sources are self-contained.
4. If research is needed, produce 3-8 targeted search queries.

Output must match ContentAnalysis schema.
"""


def _truncate_content(text: str, max_chars: int = 4000) -> str:
    """Truncate long content to fit within LLM context limits."""
    if len(text) <= max_chars:
        return text
    return text[:max_chars] + "\n... [truncated]"


def content_analyzer(state: State) -> dict:
    """LLM analyzes all ingested Drive content to derive topic, themes, and research needs."""
    drive_files = [DriveFile(**f) for f in state["drive_files"]]

    # Build a content digest for the LLM
    file_summaries = []
    for f in drive_files:
        if f.error:
            file_summaries.append(f"### {f.name} ({f.file_type.value})\n[ERROR: {f.error}]")
        else:
            file_summaries.append(
                f"### {f.name} ({f.file_type.value})\n{_truncate_content(f.content)}"
            )

    content_digest = "\n\n---\n\n".join(file_summaries)

    analyzer = llm.with_structured_output(ContentAnalysis)
    analysis = analyzer.invoke(
        [
            SystemMessage(content=CONTENT_ANALYZER_SYSTEM),
            HumanMessage(content=f"Source files:\n\n{content_digest}"),
        ]
    )

    mode = "drive_plus_research" if analysis.needs_research else "drive_only"

    return {
        "blog_topic": analysis.suggested_title,
        "key_themes": analysis.key_themes,
        "needs_research": analysis.needs_research,
        "research_queries": analysis.research_queries,
        "mode": mode,
    }


def route_after_analysis(state: State) -> str:
    return "research" if state["needs_research"] else "orchestrator"


# ============================================================
# Node 3: Research (optional, reused from bwa_backend pattern)
# ============================================================

def _tavily_search(query: str, max_results: int = 5) -> List[dict]:
    if not os.getenv("TAVILY_API_KEY"):
        return []
    try:
        from langchain_community.tools.tavily_search import TavilySearchResults
        tool = TavilySearchResults(max_results=max_results)
        results = tool.invoke({"query": query})
        out: List[dict] = []
        for r in results or []:
            out.append({
                "title": r.get("title") or "",
                "url": r.get("url") or "",
                "snippet": r.get("content") or r.get("snippet") or "",
                "published_at": r.get("published_date") or r.get("published_at"),
                "source": r.get("source"),
            })
        return out
    except Exception:
        return []


RESEARCH_SYSTEM = """You are a research synthesizer.

Given raw web search results, produce EvidenceItem objects.

Rules:
- Only include items with a non-empty url.
- Prefer relevant + authoritative sources.
- Normalize published_at to ISO YYYY-MM-DD if reliably inferable; else null.
- Keep snippets short.
- Deduplicate by URL.
"""


def research_node(state: State) -> dict:
    queries = (state.get("research_queries") or [])[:10]
    raw: List[dict] = []
    for q in queries:
        raw.extend(_tavily_search(q, max_results=6))

    if not raw:
        return {"evidence": []}

    extractor = llm.with_structured_output(EvidencePack)
    pack = extractor.invoke(
        [
            SystemMessage(content=RESEARCH_SYSTEM),
            HumanMessage(content=f"As-of date: {state['as_of']}\n\nRaw results:\n{raw}"),
        ]
    )

    dedup = {}
    for e in pack.evidence:
        if e.url:
            dedup[e.url] = e

    return {"evidence": list(dedup.values())}


# ============================================================
# Node 4: Orchestrator (Plan)
# ============================================================

ORCH_SYSTEM_DRIVE = """You are a senior technical writer and developer advocate.
Produce a highly actionable outline for a blog post based on provided source materials.

The source materials are raw notes/data from Google Drive. Your plan should
transform this raw content into a polished, reader-friendly blog post.

Requirements:
- 5-9 tasks, each with goal + 3-6 bullets + target_words (120-550).
- Ensure the blog covers the key themes identified in analysis.
- Do NOT simply reproduce the source material; restructure and polish it.
- Tags are flexible; do not force a fixed taxonomy.

If evidence from web research is available, incorporate it where relevant.

Output must match Plan schema.
"""


def orchestrator_node(state: State) -> dict:
    planner = llm.with_structured_output(Plan)
    drive_files = [DriveFile(**f) for f in state["drive_files"]]
    evidence = state.get("evidence", [])

    # Build source material summary for the planner
    source_summaries = []
    for f in drive_files:
        if not f.error:
            source_summaries.append(f"- {f.name}: {_truncate_content(f.content, 2000)}")

    source_text = "\n".join(source_summaries[:16])
    evidence_text = "\n".join(
        f"- {e.title} | {e.url}" for e in evidence[:16]
    ) if evidence else "None"

    user_prompt = (state.get("user_prompt") or "").strip()
    user_instructions = f"\nUser instructions: {user_prompt}" if user_prompt else ""

    plan = planner.invoke(
        [
            SystemMessage(content=ORCH_SYSTEM_DRIVE),
            HumanMessage(
                content=(
                    f"Blog topic: {state['blog_topic']}\n"
                    f"Key themes: {state['key_themes']}\n"
                    f"Mode: {state['mode']}\n"
                    f"As-of: {state['as_of']}"
                    f"{user_instructions}\n\n"
                    f"Source materials:\n{source_text}\n\n"
                    f"Web evidence:\n{evidence_text}"
                )
            ),
        ]
    )

    return {"plan": plan}


# ============================================================
# Node 5: Fanout
# ============================================================

def fanout(state: State):
    assert state["plan"] is not None
    # Prepare truncated source material for workers
    drive_files_truncated = []
    for f in state["drive_files"]:
        df_copy = dict(f)
        if isinstance(df_copy.get("content"), str) and len(df_copy["content"]) > 3000:
            df_copy["content"] = df_copy["content"][:3000] + "\n... [truncated]"
        drive_files_truncated.append(df_copy)

    return [
        Send(
            "worker",
            {
                "task": task.model_dump(),
                "blog_topic": state["blog_topic"],
                "mode": state["mode"],
                "as_of": state["as_of"],
                "user_prompt": state.get("user_prompt") or "",
                "plan": state["plan"].model_dump(),
                "evidence": [e.model_dump() for e in state.get("evidence", [])],
                "drive_files": drive_files_truncated[:10],
            },
        )
        for task in state["plan"].tasks
    ]


# ============================================================
# Node 6: Worker
# ============================================================

WORKER_SYSTEM = """You are a senior technical writer and developer advocate.
Write ONE section of a blog post in Markdown based on provided source materials.

Constraints:
- Cover ALL bullets in order.
- Target words ±15%.
- Output only section markdown starting with "## <Section Title>".

Source Material:
- You have access to raw source files from Google Drive. Use these as your
  primary information source.
- Restructure and polish the content; do not copy verbatim.
- If evidence from web research is available, use it to supplement.
- For claims from web evidence, attach a Markdown link ([Source](URL)).

Code:
- If requires_code==true, include at least one minimal snippet.
"""


def worker_node(payload: dict) -> dict:
    task = Task(**payload["task"])
    plan = Plan(**payload["plan"])
    evidence = [EvidenceItem(**e) for e in payload.get("evidence", [])]
    drive_files = payload.get("drive_files", [])

    bullets_text = "\n- " + "\n- ".join(task.bullets)
    evidence_text = "\n".join(
        f"- {e.title} | {e.url} | {e.published_at or 'date:unknown'}"
        for e in evidence[:20]
    )

    # Build source material excerpt for the worker
    source_excerpts = []
    for f in drive_files:
        if not f.get("error"):
            source_excerpts.append(f"[{f['name']}]: {f.get('content', '')[:2000]}")
    source_text = "\n\n".join(source_excerpts[:8])

    user_prompt = (payload.get("user_prompt") or "").strip()
    user_instructions = f"\nUser instructions: {user_prompt}" if user_prompt else ""

    section_md = llm.invoke(
        [
            SystemMessage(content=WORKER_SYSTEM),
            HumanMessage(
                content=(
                    f"Blog title: {plan.blog_title}\n"
                    f"Audience: {plan.audience}\n"
                    f"Tone: {plan.tone}\n"
                    f"Blog kind: {plan.blog_kind}\n"
                    f"Constraints: {plan.constraints}\n"
                    f"Topic: {payload['blog_topic']}\n"
                    f"Mode: {payload.get('mode')}\n"
                    f"As-of: {payload.get('as_of')}"
                    f"{user_instructions}\n\n"
                    f"Section title: {task.title}\n"
                    f"Goal: {task.goal}\n"
                    f"Target words: {task.target_words}\n"
                    f"Tags: {task.tags}\n"
                    f"requires_research: {task.requires_research}\n"
                    f"requires_citations: {task.requires_citations}\n"
                    f"requires_code: {task.requires_code}\n"
                    f"Bullets:{bullets_text}\n\n"
                    f"Source materials:\n{source_text}\n\n"
                    f"Web evidence (cite these URLs if used):\n{evidence_text}\n"
                )
            ),
        ]
    ).content.strip()

    return {"sections": [(task.id, section_md)]}


# ============================================================
# Node 7: Reducer subgraph (merge → decide images → generate images)
# ============================================================

def merge_content(state: State) -> dict:
    plan = state["plan"]
    if plan is None:
        raise ValueError("merge_content called without plan.")
    ordered_sections = [md for _, md in sorted(state["sections"], key=lambda x: x[0])]
    body = "\n\n".join(ordered_sections).strip()
    merged_md = f"# {plan.blog_title}\n\n{body}\n"
    return {"merged_md": merged_md}


DECIDE_IMAGES_SYSTEM = """You are an expert technical editor.
Decide if images/diagrams are needed for THIS blog.

Rules:
- Max 3 images total.
- Each image must materially improve understanding (diagram/flow/table-like visual).
- Insert placeholders exactly: [[IMAGE_1]], [[IMAGE_2]], [[IMAGE_3]].
- If no images needed: md_with_placeholders must equal input and images=[].
- Avoid decorative images; prefer technical diagrams with short labels.
Return strictly GlobalImagePlan.
"""


def decide_images(state: State) -> dict:
    planner = llm.with_structured_output(GlobalImagePlan)
    merged_md = state["merged_md"]
    plan = state["plan"]
    assert plan is not None

    user_prompt = (state.get("user_prompt") or "").strip()
    user_instructions = f"\nUser instructions for images: {user_prompt}" if user_prompt else ""

    image_plan = planner.invoke(
        [
            SystemMessage(content=DECIDE_IMAGES_SYSTEM),
            HumanMessage(
                content=(
                    f"Blog kind: {plan.blog_kind}\n"
                    f"Topic: {state['blog_topic']}"
                    f"{user_instructions}\n\n"
                    "Insert placeholders + propose image prompts.\n\n"
                    f"{merged_md}"
                )
            ),
        ]
    )

    return {
        "md_with_placeholders": image_plan.md_with_placeholders,
        "image_specs": [img.model_dump() for img in image_plan.images],
    }


def _gemini_generate_image_bytes(prompt: str) -> bytes:
    """Generate image bytes using Gemini."""
    from google import genai
    from google.genai import types

    api_key = os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        raise RuntimeError("GOOGLE_API_KEY is not set.")

    client = genai.Client(api_key=api_key)
    resp = client.models.generate_content(
        model="gemini-2.5-flash-image",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_modalities=["IMAGE"],
            safety_settings=[
                types.SafetySetting(
                    category="HARM_CATEGORY_DANGEROUS_CONTENT",
                    threshold="BLOCK_ONLY_HIGH",
                )
            ],
        ),
    )

    parts = getattr(resp, "parts", None)
    if not parts and getattr(resp, "candidates", None):
        try:
            parts = resp.candidates[0].content.parts
        except Exception:
            parts = None

    if not parts:
        raise RuntimeError("No image content returned.")

    for part in parts:
        inline = getattr(part, "inline_data", None)
        if inline and getattr(inline, "data", None):
            return inline.data

    raise RuntimeError("No inline image bytes found in response.")


def _safe_slug(title: str) -> str:
    s = title.strip().lower()
    s = re.sub(r"[^a-z0-9 _-]+", "", s)
    s = re.sub(r"\s+", "_", s).strip("_")
    return s or "blog"


def _make_run_dir(slug: str) -> Path:
    """Create a timestamped subfolder under output/ for this run."""
    from datetime import datetime
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    run_dir = config.OUTPUT_DIR / f"{timestamp}_{slug}"
    run_dir.mkdir(parents=True, exist_ok=True)
    return run_dir


def generate_and_place_images(state: State) -> dict:
    plan = state["plan"]
    assert plan is not None

    md = state.get("md_with_placeholders") or state["merged_md"]
    image_specs = state.get("image_specs", []) or []

    slug = _safe_slug(plan.blog_title)
    run_dir = _make_run_dir(slug)
    images_dir = run_dir / "images"

    if image_specs:
        images_dir.mkdir(parents=True, exist_ok=True)

        for spec in image_specs:
            placeholder = spec["placeholder"]
            img_filename = spec["filename"]
            out_path = images_dir / img_filename

            if not out_path.exists():
                try:
                    img_bytes = _gemini_generate_image_bytes(spec["prompt"])
                    out_path.write_bytes(img_bytes)
                except Exception as e:
                    prompt_block = (
                        f"> **[IMAGE GENERATION FAILED]** {spec.get('caption', '')}\n>\n"
                        f"> **Alt:** {spec.get('alt', '')}\n>\n"
                        f"> **Prompt:** {spec.get('prompt', '')}\n>\n"
                        f"> **Error:** {e}\n"
                    )
                    md = md.replace(placeholder, prompt_block)
                    continue

            img_md = f"![{spec['alt']}](images/{img_filename})\n*{spec['caption']}*"
            md = md.replace(placeholder, img_md)

    # Save markdown to the run subfolder
    md_filename = f"{slug}.md"
    (run_dir / md_filename).write_text(md, encoding="utf-8")

    return {"final": md, "run_output_dir": str(run_dir)}


# ============================================================
# Node 8: Upload to Google Drive output folder
# ============================================================

def upload_to_drive(state: State) -> dict:
    """Upload the run's output subfolder to the Drive output folder."""
    run_dir = Path(state["run_output_dir"])
    plan = state["plan"]
    assert plan is not None

    folder_name = run_dir.name  # e.g. "20260217_143022_my_blog_title"

    try:
        drive_folder_id = upload_folder_to_drive(
            local_dir=run_dir,
            parent_folder_id=config.DEFAULT_OUTPUT_FOLDER_ID,
            folder_name=folder_name,
        )
        drive_url = f"https://drive.google.com/drive/folders/{drive_folder_id}"
        return {
            "drive_output_folder_id": drive_folder_id,
            "drive_output_url": drive_url,
        }
    except Exception as e:
        return {
            "drive_output_folder_id": "",
            "drive_output_url": f"Upload failed: {e}",
        }


# Build reducer subgraph
reducer_graph = StateGraph(State)
reducer_graph.add_node("merge_content", merge_content)
reducer_graph.add_node("decide_images", decide_images)
reducer_graph.add_node("generate_and_place_images", generate_and_place_images)
reducer_graph.add_edge(START, "merge_content")
reducer_graph.add_edge("merge_content", "decide_images")
reducer_graph.add_edge("decide_images", "generate_and_place_images")
reducer_graph.add_edge("generate_and_place_images", END)
reducer_subgraph = reducer_graph.compile()


# ============================================================
# Build main graph
# ============================================================

g = StateGraph(State)
g.add_node("drive_ingest", drive_ingest)
g.add_node("content_analyzer", content_analyzer)
g.add_node("research", research_node)
g.add_node("orchestrator", orchestrator_node)
g.add_node("worker", worker_node)
g.add_node("reducer", reducer_subgraph)
g.add_node("upload_to_drive", upload_to_drive)

g.add_edge(START, "drive_ingest")
g.add_edge("drive_ingest", "content_analyzer")
g.add_conditional_edges(
    "content_analyzer",
    route_after_analysis,
    {"research": "research", "orchestrator": "orchestrator"},
)
g.add_edge("research", "orchestrator")
g.add_conditional_edges("orchestrator", fanout, ["worker"])
g.add_edge("worker", "reducer")
g.add_edge("reducer", "upload_to_drive")
g.add_edge("upload_to_drive", END)

app = g.compile()
