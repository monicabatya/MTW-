"""Lint workflow — health-check the wiki for structural issues."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

from . import utils
from .config import WikiConfig


@dataclass
class LintReport:
    orphan_pages: list[str] = field(default_factory=list)
    dead_links: list[tuple[str, str]] = field(default_factory=list)
    missing_frontmatter: list[str] = field(default_factory=list)
    index_drift: list[str] = field(default_factory=list)
    missing_from_index: list[str] = field(default_factory=list)

    @property
    def total_issues(self) -> int:
        return (
            len(self.orphan_pages)
            + len(self.dead_links)
            + len(self.missing_frontmatter)
            + len(self.index_drift)
            + len(self.missing_from_index)
        )

    def format(self) -> str:
        lines: list[str] = []
        lines.append(f"# Lint Report — {utils.today()}\n")

        if self.total_issues == 0:
            lines.append("No issues found. The wiki is healthy.\n")
            return "\n".join(lines)

        lines.append(f"**{self.total_issues} issue(s) found.**\n")

        if self.orphan_pages:
            lines.append("## Orphan Pages (no inbound links)\n")
            for p in self.orphan_pages:
                lines.append(f"- {p}")
            lines.append("")

        if self.dead_links:
            lines.append("## Dead Links\n")
            for src, target in self.dead_links:
                lines.append(f"- `{src}` links to `{target}` (does not exist)")
            lines.append("")

        if self.missing_frontmatter:
            lines.append("## Missing or Malformed Frontmatter\n")
            for p in self.missing_frontmatter:
                lines.append(f"- {p}")
            lines.append("")

        if self.index_drift:
            lines.append("## Listed in Index but File Missing\n")
            for p in self.index_drift:
                lines.append(f"- {p}")
            lines.append("")

        if self.missing_from_index:
            lines.append("## Exists but Not in Index\n")
            for p in self.missing_from_index:
                lines.append(f"- {p}")
            lines.append("")

        return "\n".join(lines)


def _has_frontmatter(content: str) -> bool:
    """Check if content starts with valid YAML frontmatter delimiters."""
    stripped = content.lstrip()
    if not stripped.startswith("---"):
        return False
    # Must have a closing ---
    rest = stripped[3:]
    return "\n---" in rest


def _extract_filenames_from_index(index_text: str) -> set[str]:
    """Pull all .md filenames referenced in index.md."""
    return {m.group(1) for m in re.finditer(r"\[([^\]]+\.md)\]", index_text)}


def lint(config: WikiConfig | None = None) -> LintReport:
    """Run all lint checks and return a structured report."""
    config = config or WikiConfig()
    report = LintReport()
    pages = config.wiki_pages()

    if not pages:
        return report

    # Build maps
    page_names = {p.name for p in pages}
    page_contents: dict[str, str] = {}
    outbound_links: dict[str, set[str]] = {}
    inbound_counts: dict[str, int] = {name: 0 for name in page_names}

    for page_path in pages:
        content = utils.read_text(page_path)
        name = page_path.name
        page_contents[name] = content
        links = utils.extract_links(content)
        outbound_links[name] = links

        for target in links:
            if target in inbound_counts:
                inbound_counts[target] += 1

    # 1. Orphan pages — no inbound links
    for name, count in inbound_counts.items():
        if count == 0:
            report.orphan_pages.append(name)

    # 2. Dead links — link to non-existent pages
    for source, links in outbound_links.items():
        for target in links:
            if target not in page_names:
                report.dead_links.append((source, target))

    # 3. Missing frontmatter
    for name, content in page_contents.items():
        if not _has_frontmatter(content):
            report.missing_frontmatter.append(name)

    # 4. Index drift — check index against actual pages
    index_text = utils.read_text(config.index_path)
    indexed_files = _extract_filenames_from_index(index_text)

    for indexed in indexed_files:
        if indexed not in page_names:
            report.index_drift.append(indexed)

    for name in page_names:
        if name not in indexed_files:
            report.missing_from_index.append(name)

    # Log the lint run
    utils.append_text(
        config.log_path,
        f"\n## [{utils.today()}] lint\n\n"
        f"Issues found: {report.total_issues} "
        f"(orphans: {len(report.orphan_pages)}, "
        f"dead links: {len(report.dead_links)}, "
        f"frontmatter: {len(report.missing_frontmatter)}, "
        f"index drift: {len(report.index_drift)}, "
        f"not in index: {len(report.missing_from_index)})\n",
    )

    return report
