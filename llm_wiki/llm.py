"""Thin wrapper around the Anthropic API for wiki operations."""

from __future__ import annotations

from anthropic import Anthropic

DEFAULT_MODEL = "claude-sonnet-4-20250514"
MAX_TOKENS = 8192


def ask(
    prompt: str,
    *,
    system: str = "",
    model: str = DEFAULT_MODEL,
    api_key: str,
    max_tokens: int = MAX_TOKENS,
) -> str:
    """Send a single-turn message to Claude and return the text response."""
    client = Anthropic(api_key=api_key)
    message = client.messages.create(
        model=model,
        max_tokens=max_tokens,
        system=system if system else "You are a meticulous wiki maintainer.",
        messages=[{"role": "user", "content": prompt}],
    )
    return message.content[0].text
