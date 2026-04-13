"""Query workflow — search the wiki and synthesize answers."""

from __future__ import annotations

import json

from . import llm, utils
from .config import WikiConfig

SYSTEM_PROMPT = """\
You are a knowledgeable research assistant backed by a personal wiki. Answer
questions by citing specific wiki pages. Be precise and factual."""


def _find_relevant_pages(
    question: str, config: WikiConfig
) -> list[tuple[str, str]]:
    """Use the LLM to pick relevant pages from the index, then read them."""
    index_text = utils.read_text(config.index_path)
    pages = config.wiki_pages()

    if not pages:
        return []

    page_list = "\n".join(f"- {p.name}" for p in pages)

    pick_prompt = f"""\
Given this question and the wiki index + page list, return a JSON array of
filenames (max 10) most likely to contain the answer. Return ONLY the JSON array.

Question: {question}

Index:
{index_text}

All pages:
{page_list}"""

    raw = llm.ask(pick_prompt, api_key=config.api_key, max_tokens=1024)
    cleaned = raw.strip().strip("`").strip()
    if cleaned.startswith("json"):
        cleaned = cleaned[4:].strip()

    try:
        selected = json.loads(cleaned)
    except json.JSONDecodeError:
        # Fallback: return all pages (small wikis)
        selected = [p.name for p in pages[:10]]

    result = []
    for name in selected:
        path = config.wiki_dir / name
        if path.is_file():
            result.append((name, utils.read_text(path)))
    return result


def query(question: str, config: WikiConfig | None = None) -> str:
    """Answer a question using the wiki. Returns the synthesized answer."""
    config = config or WikiConfig()

    relevant = _find_relevant_pages(question, config)

    if not relevant:
        return (
            "The wiki has no pages yet. Ingest some sources first with "
            "'llm-wiki ingest <file>'."
        )

    context_parts = []
    for name, content in relevant:
        context_parts.append(f"### {name}\n\n{content}")
    context = "\n\n---\n\n".join(context_parts)

    answer_prompt = f"""\
Answer the following question using ONLY the wiki pages provided below.
Cite pages by name when making claims (e.g., "according to src-paper.md...").
If the wiki doesn't contain enough information, say so clearly.

## Question

{question}

## Wiki Pages

{context}"""

    answer = llm.ask(answer_prompt, system=SYSTEM_PROMPT, api_key=config.api_key)

    # Log the query
    utils.append_text(
        config.log_path,
        f"\n## [{utils.today()}] query\n\n"
        f"**Q:** {question}\n\n"
        f"Pages consulted: {', '.join(name for name, _ in relevant)}\n",
    )

    return answer
