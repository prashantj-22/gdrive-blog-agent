from __future__ import annotations

import io
from pathlib import Path
from typing import List

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload, MediaFileUpload, MediaInMemoryUpload

from gdrive_blog_agent.schemas import DriveFile, FileType
from gdrive_blog_agent import config


# ============================================================
# Authentication
# ============================================================

def authenticate(
    credentials_path: Path | None = None,
    token_path: Path | None = None,
    scopes: list[str] | None = None,
) -> Credentials:
    """
    OAuth 2.0 flow with token caching.
    Opens a browser on first run; subsequent runs use cached token.json.
    """
    credentials_path = credentials_path or config.GDRIVE_CREDENTIALS_FILE
    token_path = token_path or config.GDRIVE_TOKEN_FILE
    scopes = scopes or config.GDRIVE_SCOPES

    creds = None
    if token_path.exists():
        creds = Credentials.from_authorized_user_file(str(token_path), scopes)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(str(credentials_path), scopes)
            creds = flow.run_local_server(
                port=config.OAUTH_PORT,
                access_type="offline",
                prompt="consent",
            )
        token_path.write_text(creds.to_json())

    return creds


def get_drive_service(creds: Credentials):
    """Build and return the Google Drive v3 API service."""
    return build("drive", "v3", credentials=creds)


# ============================================================
# File type classification
# ============================================================

_MIME_MAP = {
    "application/vnd.google-apps.document": FileType.GOOGLE_DOC,
    "application/vnd.google-apps.spreadsheet": FileType.SPREADSHEET,
    "application/pdf": FileType.PDF,
}


def _classify_mime_type(mime_type: str) -> FileType:
    if mime_type in _MIME_MAP:
        return _MIME_MAP[mime_type]
    if mime_type.startswith("text/"):
        return FileType.PLAIN_TEXT
    return FileType.UNKNOWN


# ============================================================
# File listing
# ============================================================

def list_files_in_folder(service, folder_id: str) -> List[dict]:
    """List all non-trashed files in a Drive folder. Handles pagination."""
    results: List[dict] = []
    page_token = None

    while True:
        resp = service.files().list(
            q=f"'{folder_id}' in parents and trashed=false",
            fields="nextPageToken, files(id, name, mimeType, modifiedTime, size)",
            pageSize=100,
            pageToken=page_token,
            supportsAllDrives=True,
            includeItemsFromAllDrives=True,
        ).execute()

        results.extend(resp.get("files", []))
        page_token = resp.get("nextPageToken")
        if not page_token:
            break

    return results


# ============================================================
# Content extraction per file type
# ============================================================

def _export_google_doc(service, file_id: str) -> str:
    """Export a Google Doc as plain text."""
    content = service.files().export(fileId=file_id, mimeType="text/plain").execute()
    if isinstance(content, bytes):
        return content.decode("utf-8", errors="replace")
    return str(content)


def _export_google_sheet(service, file_id: str) -> str:
    """Export a Google Sheet as CSV."""
    content = service.files().export(fileId=file_id, mimeType="text/csv").execute()
    if isinstance(content, bytes):
        return content.decode("utf-8", errors="replace")
    return str(content)


def _download_file_bytes(service, file_id: str) -> bytes:
    """Download a binary file from Drive."""
    request = service.files().get_media(fileId=file_id, supportsAllDrives=True)
    buf = io.BytesIO()
    downloader = MediaIoBaseDownload(buf, request)
    done = False
    while not done:
        _, done = downloader.next_chunk()
    return buf.getvalue()


def _download_and_extract_pdf(service, file_id: str) -> str:
    """Download a PDF and extract text using pypdf."""
    from pypdf import PdfReader

    pdf_bytes = _download_file_bytes(service, file_id)
    reader = PdfReader(io.BytesIO(pdf_bytes))
    pages = [page.extract_text() or "" for page in reader.pages]
    return "\n\n".join(pages)


def _download_plain_text(service, file_id: str) -> str:
    """Download a plain text file."""
    raw = _download_file_bytes(service, file_id)
    return raw.decode("utf-8", errors="replace")


# ============================================================
# High-level: fetch entire folder
# ============================================================

def fetch_folder_contents(
    folder_id: str,
    credentials_path: Path | None = None,
    token_path: Path | None = None,
) -> List[DriveFile]:
    """
    Authenticate, list all files in a Drive folder, and extract content from each.
    Returns a list of DriveFile objects. Errors on individual files are captured
    in DriveFile.error so the pipeline can continue with partial content.
    """
    creds = authenticate(credentials_path, token_path)
    service = get_drive_service(creds)
    file_metas = list_files_in_folder(service, folder_id)

    drive_files: List[DriveFile] = []

    for meta in file_metas:
        file_id = meta["id"]
        name = meta.get("name", "unknown")
        mime_type = meta.get("mimeType", "")
        file_type = _classify_mime_type(mime_type)

        content = ""
        error = None

        try:
            if file_type == FileType.GOOGLE_DOC:
                content = _export_google_doc(service, file_id)
            elif file_type == FileType.SPREADSHEET:
                content = _export_google_sheet(service, file_id)
            elif file_type == FileType.PDF:
                content = _download_and_extract_pdf(service, file_id)
            elif file_type == FileType.PLAIN_TEXT:
                content = _download_plain_text(service, file_id)
            else:
                error = f"Unsupported file type: {mime_type}"
        except Exception as e:
            error = f"Failed to extract content: {e}"

        drive_files.append(
            DriveFile(
                file_id=file_id,
                name=name,
                mime_type=mime_type,
                file_type=file_type,
                content=content,
                metadata={
                    "modifiedTime": meta.get("modifiedTime", ""),
                    "size": meta.get("size", ""),
                },
                error=error,
            )
        )

    return drive_files


# ============================================================
# Local folder ingestion
# ============================================================

_EXT_MAP = {
    ".txt":  ("text/plain",       FileType.PLAIN_TEXT),
    ".md":   ("text/markdown",    FileType.PLAIN_TEXT),
    ".rst":  ("text/plain",       FileType.PLAIN_TEXT),
    ".pdf":  ("application/pdf",  FileType.PDF),
    ".csv":  ("text/csv",         FileType.SPREADSHEET),
    ".tsv":  ("text/tsv",         FileType.SPREADSHEET),
    ".json": ("application/json", FileType.PLAIN_TEXT),
    ".yaml": ("text/yaml",        FileType.PLAIN_TEXT),
    ".yml":  ("text/yaml",        FileType.PLAIN_TEXT),
}


def _read_local_file(file_path: Path) -> tuple[str, str | None]:
    """Return (content, error_or_None) for a local file."""
    suffix = file_path.suffix.lower()
    _, file_type = _EXT_MAP.get(suffix, ("", FileType.UNKNOWN))
    try:
        if file_type == FileType.PDF:
            from pypdf import PdfReader
            reader = PdfReader(str(file_path))
            pages = [page.extract_text() or "" for page in reader.pages]
            return "\n\n".join(pages), None
        else:
            return file_path.read_text(encoding="utf-8", errors="replace"), None
    except Exception as e:
        return "", f"Failed to read: {e}"


def fetch_local_folder_contents(folder_path: str | Path) -> List[DriveFile]:
    """
    Read all supported files from a local folder.
    Returns a list of DriveFile objects (same schema as Drive ingest).
    """
    folder = Path(folder_path)
    if not folder.exists() or not folder.is_dir():
        raise ValueError(f"Local folder not found: {folder}")

    drive_files: List[DriveFile] = []

    for file_path in sorted(folder.iterdir()):
        if not file_path.is_file():
            continue
        suffix = file_path.suffix.lower()
        mime_type, file_type = _EXT_MAP.get(suffix, ("application/octet-stream", FileType.UNKNOWN))
        if file_type == FileType.UNKNOWN:
            drive_files.append(DriveFile(
                file_id=str(file_path),
                name=file_path.name,
                mime_type=mime_type,
                file_type=file_type,
                content="",
                metadata={"size": str(file_path.stat().st_size)},
                error=f"Unsupported file type: {suffix}",
            ))
            continue

        content, error = _read_local_file(file_path)
        drive_files.append(DriveFile(
            file_id=str(file_path),
            name=file_path.name,
            mime_type=mime_type,
            file_type=file_type,
            content=content,
            metadata={"size": str(file_path.stat().st_size)},
            error=error,
        ))

    return drive_files


def ingest_uploaded_files(uploaded_files: list) -> List[DriveFile]:
    """
    Convert a list of Streamlit UploadedFile objects into DriveFile objects.
    Reads content from the in-memory bytes.
    """
    drive_files: List[DriveFile] = []

    for uf in uploaded_files:
        name = uf.name
        suffix = Path(name).suffix.lower()
        mime_type, file_type = _EXT_MAP.get(suffix, ("application/octet-stream", FileType.UNKNOWN))

        if file_type == FileType.UNKNOWN:
            drive_files.append(DriveFile(
                file_id=name,
                name=name,
                mime_type=mime_type,
                file_type=file_type,
                content="",
                metadata={},
                error=f"Unsupported file type: {suffix}",
            ))
            continue

        content = ""
        error = None
        try:
            raw = uf.read()
            if file_type == FileType.PDF:
                import io as _io
                from pypdf import PdfReader
                reader = PdfReader(_io.BytesIO(raw))
                pages = [page.extract_text() or "" for page in reader.pages]
                content = "\n\n".join(pages)
            else:
                content = raw.decode("utf-8", errors="replace")
        except Exception as e:
            error = f"Failed to read: {e}"

        drive_files.append(DriveFile(
            file_id=name,
            name=name,
            mime_type=mime_type,
            file_type=file_type,
            content=content,
            metadata={},
            error=error,
        ))

    return drive_files


# ============================================================
# Upload to Google Drive
# ============================================================

def create_drive_folder(service, folder_name: str, parent_folder_id: str) -> str:
    """Create a subfolder in Drive and return its ID."""
    metadata = {
        "name": folder_name,
        "mimeType": "application/vnd.google-apps.folder",
        "parents": [parent_folder_id],
    }
    folder = service.files().create(body=metadata, fields="id").execute()
    return folder["id"]


def upload_file_to_drive(
    service,
    file_path: Path,
    parent_folder_id: str,
    mime_type: str | None = None,
) -> str:
    """Upload a local file to a Drive folder. Returns the file ID."""
    if mime_type is None:
        suffix = file_path.suffix.lower()
        mime_type = {
            ".md": "text/markdown",
            ".png": "image/png",
            ".jpg": "image/jpeg",
            ".jpeg": "image/jpeg",
            ".gif": "image/gif",
            ".svg": "image/svg+xml",
        }.get(suffix, "application/octet-stream")

    media = MediaFileUpload(str(file_path), mimetype=mime_type, resumable=True)
    metadata = {
        "name": file_path.name,
        "parents": [parent_folder_id],
    }
    uploaded = service.files().create(
        body=metadata, media_body=media, fields="id",
    ).execute()
    return uploaded["id"]


def upload_folder_to_drive(
    local_dir: Path,
    parent_folder_id: str,
    folder_name: str,
) -> str:
    """
    Create a subfolder in Drive and upload all files from local_dir into it.
    Returns the Drive folder ID.
    """
    creds = authenticate()
    service = get_drive_service(creds)

    drive_folder_id = create_drive_folder(service, folder_name, parent_folder_id)

    # Upload all files in the directory (non-recursive for top-level)
    if local_dir.exists() and local_dir.is_dir():
        for item in sorted(local_dir.iterdir()):
            if item.is_file():
                upload_file_to_drive(service, item, drive_folder_id)
            elif item.is_dir():
                # Upload subdirectories (e.g., images/)
                sub_id = create_drive_folder(service, item.name, drive_folder_id)
                for sub_file in sorted(item.iterdir()):
                    if sub_file.is_file():
                        upload_file_to_drive(service, sub_file, sub_id)

    return drive_folder_id
