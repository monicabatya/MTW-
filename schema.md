# LLM Wiki Schema

This file defines the conventions, workflows, and structure for maintaining this
knowledge wiki. It is the "constitution" of the wiki — the LLM reads it before
every operation to stay disciplined and consistent.

You and the LLM co-evolve this schema over time as you figure out what works.

---

## Directory Layout

```
raw/            # Immutable source documents (articles, PDFs, notes)
raw/assets/     # Downloaded images and media from clipped sources
wiki/           # LLM-generated markdown pages (the wiki itself)
wiki/index.md   # Content catalog — every page listed with summary
wiki/log.md     # Append-only chronological record of operations
schema.md       # This file — conventions and workflows
```

## Page Types

- **Source pages** (`wiki/src-*.md`): Summaries of individual raw sources.
  Frontmatter includes `source`, `date_ingested`, `tags`.
- **Entity pages** (`wiki/entity-*.md`): People, organizations, tools, projects.
  Frontmatter includes `type: entity`, `aliases`, `tags`.
- **Concept pages** (`wiki/concept-*.md`): Ideas, techniques, patterns, themes.
  Frontmatter includes `type: concept`, `tags`.
- **Index** (`wiki/index.md`): Auto-maintained catalog of all pages.
- **Log** (`wiki/log.md`): Append-only operation history.

## Frontmatter

Every wiki page (except index.md and log.md) uses YAML frontmatter:

```yaml
---
title: Page Title
type: source | entity | concept
tags: [tag1, tag2]
date_created: YYYY-MM-DD
date_modified: YYYY-MM-DD
sources: [src-filename1, src-filename2]
---
```

## Cross-References

Use markdown links to connect pages: `[Display Text](concept-name.md)`.
Prefer relative links within the wiki directory. Every page should link to at
least one other page — orphan pages are flagged by lint.

## Workflows

### Ingest

1. Read the raw source document.
2. Create a source summary page (`wiki/src-*.md`) with key takeaways.
3. Identify entities and concepts mentioned in the source.
4. For each entity/concept, either create a new page or update the existing one
   with information from this source (add the source to its `sources` list).
5. Ensure all new/updated pages cross-reference each other where relevant.
6. Update `wiki/index.md` — add new entries, update summaries if needed.
7. Append an entry to `wiki/log.md`.

### Query

1. Read `wiki/index.md` to locate relevant pages.
2. Read the relevant pages.
3. Synthesize an answer with `[[page]]` citations.
4. If the answer reveals a gap or valuable synthesis, file it as a new
   concept page and update the index.

### Lint

Periodic health check. Scan for:
- **Orphan pages**: no inbound links from other pages.
- **Dead links**: references to pages that don't exist.
- **Missing cross-references**: pages that discuss the same topic but don't link.
- **Stale claims**: information superseded by newer sources.
- **Frontmatter issues**: missing or malformed YAML frontmatter.
- **Index drift**: pages that exist but aren't listed in index.md.
- **Concepts without pages**: important terms mentioned repeatedly but lacking
  a dedicated concept page.

## Naming Conventions

- Filenames: lowercase, hyphenated, prefixed by type.
  Examples: `src-attention-is-all-you-need.md`, `entity-openai.md`,
  `concept-transformer-architecture.md`
- Tags: lowercase, hyphenated. Example: `machine-learning`, `nlp`.

## Tone

Wiki pages should be clear, factual, and concise. Write for a knowledgeable
reader. Avoid filler. Prefer bullet points for lists of facts. Use prose for
explanations and synthesis.
