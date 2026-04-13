"""Command-line interface for LLM Wiki."""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

import click
from rich.console import Console
from rich.panel import Panel

from . import __version__
from .config import WikiConfig

console = Console()

SCAFFOLD_FILES = {
    "schema.md",
    "wiki/index.md",
    "wiki/log.md",
    "raw/.gitkeep",
    "raw/assets/.gitkeep",
}


@click.group()
@click.version_option(version=__version__)
def cli() -> None:
    """LLM Wiki — an LLM-maintained personal knowledge base.

    Inspired by Andrej Karpathy's LLM Wiki pattern. Ingest raw sources, query
    your compiled knowledge, and lint for structural issues.
    """


@cli.command()
@click.argument("directory", default=".", type=click.Path())
def init(directory: str) -> None:
    """Initialize a new wiki project in DIRECTORY (default: current dir)."""
    root = Path(directory).resolve()
    root.mkdir(parents=True, exist_ok=True)

    config = WikiConfig(root=root)
    config.ensure_dirs()

    # Copy scaffold files from the package's sibling directory if they don't exist
    pkg_root = Path(__file__).resolve().parent.parent

    created = []
    for rel in SCAFFOLD_FILES:
        dest = root / rel
        src = pkg_root / rel
        if not dest.exists():
            dest.parent.mkdir(parents=True, exist_ok=True)
            if src.exists():
                shutil.copy2(src, dest)
                created.append(rel)
            else:
                # Create minimal defaults
                dest.touch()
                created.append(f"{rel} (empty)")

    if created:
        console.print(
            Panel(
                "\n".join(f"  + {f}" for f in created),
                title="[bold green]Wiki initialized[/]",
                subtitle=str(root),
            )
        )
    else:
        console.print("[yellow]Wiki already initialized — all files exist.[/]")


@cli.command()
@click.argument("source", type=click.Path(exists=True))
@click.option("--root", type=click.Path(exists=True), default=None, help="Wiki root directory.")
def ingest(source: str, root: str | None) -> None:
    """Ingest a raw source file into the wiki.

    SOURCE is the path to the document to ingest (text, markdown, etc.).
    """
    from .ingest import ingest as do_ingest

    config = WikiConfig(root=Path(root)) if root else WikiConfig()
    source_path = Path(source).resolve()

    console.print(f"[bold]Ingesting:[/] {source_path.name}")
    try:
        result = do_ingest(source_path, config)
    except Exception as exc:
        console.print(f"[red]Error:[/] {exc}")
        sys.exit(1)

    console.print(
        Panel(
            f"Source page: {result['source_page']}\n"
            f"Entities:    {', '.join(result['entities']) or '(none)'}\n"
            f"Concepts:    {', '.join(result['concepts']) or '(none)'}",
            title="[bold green]Ingest complete[/]",
        )
    )


@cli.command()
@click.argument("question", nargs=-1, required=True)
@click.option("--root", type=click.Path(exists=True), default=None, help="Wiki root directory.")
def query(question: tuple[str, ...], root: str | None) -> None:
    """Ask a question and get an answer from the wiki.

    QUESTION is the natural-language question (multiple words accepted).
    """
    from .query import query as do_query

    config = WikiConfig(root=Path(root)) if root else WikiConfig()
    q = " ".join(question)

    console.print(f"[bold]Question:[/] {q}\n")
    try:
        answer = do_query(q, config)
    except Exception as exc:
        console.print(f"[red]Error:[/] {exc}")
        sys.exit(1)

    console.print(Panel(answer, title="[bold cyan]Answer[/]"))


@cli.command()
@click.option("--root", type=click.Path(exists=True), default=None, help="Wiki root directory.")
def lint(root: str | None) -> None:
    """Run health checks on the wiki and report issues."""
    from .lint import lint as do_lint

    config = WikiConfig(root=Path(root)) if root else WikiConfig()

    console.print("[bold]Running lint checks...[/]\n")
    report = do_lint(config)

    if report.total_issues == 0:
        console.print("[bold green]No issues found. Wiki is healthy.[/]")
    else:
        console.print(report.format())


@cli.command()
@click.option("--root", type=click.Path(exists=True), default=None, help="Wiki root directory.")
def status(root: str | None) -> None:
    """Show wiki statistics."""
    config = WikiConfig(root=Path(root)) if root else WikiConfig()
    pages = config.wiki_pages()

    sources = [p for p in pages if p.name.startswith("src-")]
    entities = [p for p in pages if p.name.startswith("entity-")]
    concepts = [p for p in pages if p.name.startswith("concept-")]
    other = [p for p in pages if p not in sources + entities + concepts]

    console.print(
        Panel(
            f"Wiki root:  {config.root}\n"
            f"Total pages: {len(pages)}\n"
            f"  Sources:   {len(sources)}\n"
            f"  Entities:  {len(entities)}\n"
            f"  Concepts:  {len(concepts)}\n"
            f"  Other:     {len(other)}",
            title="[bold]Wiki Status[/]",
        )
    )


if __name__ == "__main__":
    cli()
