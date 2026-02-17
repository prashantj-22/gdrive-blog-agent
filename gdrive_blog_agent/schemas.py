from __future__ import annotations

from enum import Enum
from typing import List, Optional, Literal

from pydantic import BaseModel, Field


# ============================================================
# Schemas reused from bwa_backend.py
# ============================================================

class Task(BaseModel):
    id: int
    title: str
    goal: str = Field(..., description="One sentence describing what the reader should do/understand.")
    bullets: List[str] = Field(..., min_length=3, max_length=6)
    target_words: int = Field(..., description="Target words (120–550).")

    tags: List[str] = Field(default_factory=list)
    requires_research: bool = False
    requires_citations: bool = False
    requires_code: bool = False


class Plan(BaseModel):
    blog_title: str
    audience: str
    tone: str
    blog_kind: Literal["explainer", "tutorial", "news_roundup", "comparison", "system_design"] = "explainer"
    constraints: List[str] = Field(default_factory=list)
    tasks: List[Task]


class EvidenceItem(BaseModel):
    title: str
    url: str
    published_at: Optional[str] = None
    snippet: Optional[str] = None
    source: Optional[str] = None


class EvidencePack(BaseModel):
    evidence: List[EvidenceItem] = Field(default_factory=list)


class ImageSpec(BaseModel):
    placeholder: str = Field(..., description="e.g. [[IMAGE_1]]")
    filename: str = Field(..., description="Save under images/, e.g. qkv_flow.png")
    alt: str
    caption: str
    prompt: str = Field(..., description="Prompt to send to the image model.")
    size: Literal["1024x1024", "1024x1536", "1536x1024"] = "1024x1024"
    quality: Literal["low", "medium", "high"] = "medium"


class GlobalImagePlan(BaseModel):
    md_with_placeholders: str
    images: List[ImageSpec] = Field(default_factory=list)


# ============================================================
# New schemas for Google Drive Blog Agent
# ============================================================

class FileType(str, Enum):
    GOOGLE_DOC = "google_doc"
    PDF = "pdf"
    SPREADSHEET = "spreadsheet"
    PLAIN_TEXT = "plain_text"
    UNKNOWN = "unknown"


class DriveFile(BaseModel):
    """Structured representation of a fetched Drive file."""
    file_id: str
    name: str
    mime_type: str
    file_type: FileType
    content: str
    metadata: dict = Field(default_factory=dict)
    error: Optional[str] = None


class ContentAnalysis(BaseModel):
    """Output of the ContentAnalyzer node."""
    suggested_title: str
    audience: str
    key_themes: List[str] = Field(..., min_length=1, max_length=10)
    needs_research: bool
    research_reason: str = ""
    research_queries: List[str] = Field(default_factory=list)
