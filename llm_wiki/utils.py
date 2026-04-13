"""Shared utilities for LLM Wiki."""

from __future__ import annotations

import re
from datetime import datetime, timezone
from pathlib import Path


def today() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def slugify(text: str) -> str:
    """Convert text to a lowercase-hyphenated filename slug."""
    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_]+", "-", text)
    text = re.sub(r"-+", "-", text)
    return text.strip("-")


def extract_links(content: str) -> set[str]:
    """Extract all markdown link targets from content (relative .md files)."""
    return {
        m.group(1)
        for m in re.finditer(r"\[.*?\]\(([^)]+\.md)\)", content)
    }


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def write_text(path: Path, content: str) -> None:
    path.write_text(content, encoding="utf-8")


def append_text(path: Path, content: str) -> None:
    with path.open("a", encoding="utf-8") as f:
        f.write(content)
