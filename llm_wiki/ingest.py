"""Ingest workflow — process a raw source into wiki pages."""

from __future__ import annotations

import json
from pathlib import Path

from . import llm, utils
from .config import WikiConfig

SYSTEM_PROMPT = """\
You are a meticulous wiki maintainer. Your job is to read a raw source document
and produce structured wiki output. Follow the schema conventions exactly.

Output ONLY valid JSON — no markdown fences, no commentary outside the JSON."""


def _build_ingest_prompt(source_text: str, schema: str, index: str) -> str:
    return f"""\
## Task

Read the source document below and produce wiki content according to the schema.

## Schema (conventions to follow)

{schema}

## Current Wiki Index

{index}

## Source Document

{source_text}

## Instructions

Analyze the source and return a JSON object with these keys:

1. "source_page": {{
     "filename": "src-<slug>.md",
     "content": "<full markdown page with YAML frontmatter>"
   }}

2. "entity_pages": [
     {{
       "filename": "entity-<slug>.md",
       "content": "<full markdown page>",
       "is_new": true/false
     }}, ...
   ]
   List entities (people, orgs, tools, projects) mentioned in the source.
   For existing entities (check the index), provide updated content that
   integrates new information. For new entities, provide a complete new page.

3. "concept_pages": [
     {{
       "filename": "concept-<slug>.md",
       "content": "<full markdown page>",
       "is_new": true/false
     }}, ...
   ]
   Same as above but for concepts, ideas, techniques, patterns.

4. "index_updates": {{
     "new_entries": [
       {{"filename": "...", "summary": "one-line summary", "section": "Sources|Entities|Concepts"}}
     ],
     "updated_entries": [
       {{"filename": "...", "summary": "updated one-line summary", "section": "Sources|Entities|Concepts"}}
     ]
   }}

5. "log_entry": "Short one-line description of what was ingested."

Ensure every page has YAML frontmatter, cross-references to related pages, and
that the source page links to relevant entity/concept pages and vice-versa.
Return ONLY the JSON object."""


def _apply_index_updates(
    config: WikiConfig, updates: dict
) -> None:
    """Update index.md with new and modified entries."""
    index_text = utils.read_text(config.index_path)

    for entry in updates.get("new_entries", []):
        section = entry["section"]
        filename = entry["filename"]
        summary = entry["summary"]
        line = f"- [{filename}]({filename}) — {summary}"
        placeholder = f"_No {'source' if section == 'Sources' else section.lower()} pages yet._"

        if placeholder in index_text:
            index_text = index_text.replace(placeholder, line)
        else:
            # Append under the right section header
            section_header = f"## {section}"
            if section_header in index_text:
                idx = index_text.index(section_header) + len(section_header)
                # Find the end of this section (next ## or EOF)
                next_section = index_text.find("\n## ", idx)
                insert_at = next_section if next_section != -1 else len(index_text)
                index_text = (
                    index_text[:insert_at].rstrip()
                    + "\n"
                    + line
                    + "\n"
                    + index_text[insert_at:]
                )

    for entry in updates.get("updated_entries", []):
        filename = entry["filename"]
        summary = entry["summary"]
        new_line = f"- [{filename}]({filename}) — {summary}"
        # Replace existing line for this filename
        lines = index_text.split("\n")
        for i, existing in enumerate(lines):
            if filename in existing and existing.strip().startswith("- ["):
                lines[i] = new_line
                break
        index_text = "\n".join(lines)

    utils.write_text(config.index_path, index_text)


def ingest(source_path: Path, config: WikiConfig | None = None) -> dict:
    """Ingest a single source file into the wiki.

    Returns a summary dict with keys: source_page, entities, concepts, log_entry.
    """
    config = config or WikiConfig()

    source_text = utils.read_text(source_path)
    schema = utils.read_text(config.schema_path)
    index = utils.read_text(config.index_path)

    prompt = _build_ingest_prompt(source_text, schema, index)
    raw_response = llm.ask(prompt, system=SYSTEM_PROMPT, api_key=config.api_key)

    # Strip markdown fences if the model wraps the JSON
    cleaned = raw_response.strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.split("\n", 1)[1]
    if cleaned.endswith("```"):
        cleaned = cleaned.rsplit("```", 1)[0]
    cleaned = cleaned.strip()

    result = json.loads(cleaned)

    # Write source page
    src = result["source_page"]
    utils.write_text(config.wiki_dir / src["filename"], src["content"])

    # Write entity pages
    entities_written = []
    for page in result.get("entity_pages", []):
        utils.write_text(config.wiki_dir / page["filename"], page["content"])
        entities_written.append(page["filename"])

    # Write concept pages
    concepts_written = []
    for page in result.get("concept_pages", []):
        utils.write_text(config.wiki_dir / page["filename"], page["content"])
        concepts_written.append(page["filename"])

    # Update index
    _apply_index_updates(config, result.get("index_updates", {}))

    # Append to log
    log_entry = result.get("log_entry", f"Ingested {source_path.name}")
    utils.append_text(
        config.log_path,
        f"\n## [{utils.today()}] ingest | {source_path.name}\n\n{log_entry}\n\n"
        f"Pages written: {src['filename']}"
        + (f", {', '.join(entities_written)}" if entities_written else "")
        + (f", {', '.join(concepts_written)}" if concepts_written else "")
        + "\n",
    )

    return {
        "source_page": src["filename"],
        "entities": entities_written,
        "concepts": concepts_written,
        "log_entry": log_entry,
    }
