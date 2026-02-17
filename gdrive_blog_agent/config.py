from __future__ import annotations

import json
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

# Project root (gdrive_blog_agent/)
_PKG_DIR = Path(__file__).resolve().parent

# Google Drive OAuth
GDRIVE_CREDENTIALS_FILE = Path(os.getenv("GDRIVE_CREDENTIALS_FILE", str(_PKG_DIR / "credentials.json")))
GDRIVE_TOKEN_FILE = Path(os.getenv("GDRIVE_TOKEN_FILE", str(_PKG_DIR / "token.json")))
GDRIVE_SCOPES = ["https://www.googleapis.com/auth/drive"]


def _ensure_credentials_file() -> None:
    """Generate credentials.json from env vars if it doesn't exist."""
    if GDRIVE_CREDENTIALS_FILE.exists():
        return

    client_id = os.getenv("GDRIVE_CLIENT_ID", "")
    client_secret = os.getenv("GDRIVE_CLIENT_SECRET", "")
    if not client_id or not client_secret:
        return

    redirect_uris = [
        u.strip()
        for u in os.getenv("GDRIVE_REDIRECT_URIS", "http://localhost:8090/").split(",")
        if u.strip()
    ]

    credentials = {
        "web": {
            "client_id": client_id,
            "project_id": os.getenv("GDRIVE_PROJECT_ID", ""),
            "auth_uri": "https://accounts.google.com/o/oauth2/auth",
            "token_uri": "https://oauth2.googleapis.com/token",
            "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
            "client_secret": client_secret,
            "redirect_uris": redirect_uris,
        }
    }

    GDRIVE_CREDENTIALS_FILE.parent.mkdir(parents=True, exist_ok=True)
    GDRIVE_CREDENTIALS_FILE.write_text(json.dumps(credentials, indent=2))


_ensure_credentials_file()

# Default folder IDs
DEFAULT_SOURCE_FOLDER_ID = "18BLoYEzkKvHVyCe0tylsFXiF801aK7dd"
DEFAULT_OUTPUT_FOLDER_ID = "1WftdViMVQYdZ-XLULYjKpP00cLQ3UrBO"

# OAuth local server port (must match redirect_uris in credentials.json)
OAUTH_PORT = 8090

# LLM Provider: "openai" or "gemini"
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "gemini")

# OpenAI settings
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

# Gemini settings
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")

# API keys
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")

# Optional
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY", "")

# Output
OUTPUT_DIR = Path(os.getenv("OUTPUT_DIR", "output"))
IMAGES_DIR = OUTPUT_DIR / "images"


def validate_config() -> list[str]:
    """Return list of configuration errors (empty means OK)."""
    errors: list[str] = []

    if LLM_PROVIDER == "openai" and not os.getenv("OPENAI_API_KEY"):
        errors.append("LLM_PROVIDER=openai but OPENAI_API_KEY is not set.")
    elif LLM_PROVIDER == "gemini" and not os.getenv("GOOGLE_API_KEY"):
        errors.append("LLM_PROVIDER=gemini but GOOGLE_API_KEY is not set.")
    elif LLM_PROVIDER not in ("openai", "gemini"):
        errors.append(f"Unknown LLM_PROVIDER: {LLM_PROVIDER}. Use 'openai' or 'gemini'.")

    if not GDRIVE_CREDENTIALS_FILE.exists():
        errors.append(f"Google Drive credentials file not found: {GDRIVE_CREDENTIALS_FILE}")

    return errors
