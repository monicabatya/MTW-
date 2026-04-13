# LLM Wiki

An LLM-maintained personal knowledge base, inspired by
[Andrej Karpathy's LLM Wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f).

Instead of asking an LLM the same questions over raw documents every time, you
**ingest** sources once — the LLM compiles them into a persistent, interlinked
wiki of markdown files that keeps getting richer with every source you add.

## Architecture

```
raw/              # Immutable source documents you collect
raw/assets/       # Images and media from clipped sources
wiki/             # LLM-generated markdown pages (the wiki)
wiki/index.md     # Content catalog — one-line summary per page
wiki/log.md       # Append-only record of all operations
schema.md         # Conventions, workflows, naming rules
```

Three page types live in `wiki/`:

| Prefix      | Purpose                                    |
|-------------|--------------------------------------------|
| `src-*`     | Summary of a single raw source             |
| `entity-*`  | Person, org, tool, or project              |
| `concept-*` | Idea, technique, pattern, or theme         |

## Quickstart

```bash
# Install
pip install -e .

# Set your Anthropic API key
export ANTHROPIC_API_KEY="sk-ant-..."

# Initialize a new wiki (or use the one already in this repo)
llm-wiki init my-wiki
cd my-wiki

# Ingest a source document
llm-wiki ingest raw/some-article.md

# Ask a question
llm-wiki query "What are the key differences between X and Y?"

# Run health checks
llm-wiki lint

# View wiki stats
llm-wiki status
```

## Operations

### Ingest

Reads a raw source file and produces wiki pages:

1. Creates a **source page** summarizing the document.
2. Creates or updates **entity pages** for people, orgs, and tools mentioned.
3. Creates or updates **concept pages** for ideas and techniques.
4. Updates `wiki/index.md` with new entries.
5. Appends an entry to `wiki/log.md`.

A single source typically touches 5-15 wiki pages.

### Query

Searches the wiki index, reads relevant pages, and synthesizes an answer with
citations back to specific wiki pages.

### Lint

Structural health check that flags:

- Orphan pages (no inbound links)
- Dead links (references to non-existent pages)
- Missing YAML frontmatter
- Index drift (index out of sync with actual pages)

## Configuration

The wiki's behavior is governed by `schema.md` — edit it to customize naming
conventions, frontmatter fields, page types, and workflow details. You and the
LLM co-evolve this file over time.

## Viewing the Wiki

The generated markdown files are fully compatible with
[Obsidian](https://obsidian.md). Open the `wiki/` folder as an Obsidian vault
to get graph visualization, backlink tracking, and full-text search.

## Requirements

- Python 3.10+
- An [Anthropic API key](https://console.anthropic.com/)
