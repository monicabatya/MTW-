"""Configuration and path management for LLM Wiki."""

from __future__ import annotations

import os
from pathlib import Path


def find_wiki_root(start: Path | None = None) -> Path:
    """Walk up from `start` (default: cwd) to find a directory containing schema.md."""
    current = (start or Path.cwd()).resolve()
    for directory in [current, *current.parents]:
        if (directory / "schema.md").is_file():
            return directory
    raise FileNotFoundError(
        "Could not find wiki root (no schema.md found in any parent directory). "
        "Run 'llm-wiki init' first or cd into your wiki project."
    )


class WikiConfig:
    """Paths and settings derived from the wiki root directory."""

    def __init__(self, root: Path | None = None) -> None:
        self.root = find_wiki_root(root) if root is None else root.resolve()
        self.raw_dir = self.root / "raw"
        self.assets_dir = self.raw_dir / "assets"
        self.wiki_dir = self.root / "wiki"
        self.schema_path = self.root / "schema.md"
        self.index_path = self.wiki_dir / "index.md"
        self.log_path = self.wiki_dir / "log.md"

    @property
    def api_key(self) -> str:
        key = os.environ.get("ANTHROPIC_API_KEY", "")
        if not key:
            raise EnvironmentError(
                "ANTHROPIC_API_KEY environment variable is not set. "
                "Export it before running llm-wiki."
            )
        return key

    def wiki_pages(self) -> list[Path]:
        """Return all .md files in the wiki dir, excluding index and log."""
        excluded = {self.index_path.name, self.log_path.name}
        return sorted(
            p for p in self.wiki_dir.glob("*.md") if p.name not in excluded
        )

    def ensure_dirs(self) -> None:
        self.raw_dir.mkdir(parents=True, exist_ok=True)
        self.assets_dir.mkdir(parents=True, exist_ok=True)
        self.wiki_dir.mkdir(parents=True, exist_ok=True)
