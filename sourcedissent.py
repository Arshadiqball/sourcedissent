"""sourcedissent — keep disagreements only when they quote the corpus."""
from __future__ import annotations


def dissent(author: list[str], critic: list[str], quotes: list[str]) -> list[str]:
    usable = [quote for quote in quotes if len(quote.strip()) >= 8]
    if not usable:
        raise ValueError("at least one quote of 8 characters required")
    author_set = {line.strip() for line in author}
    kept = []
    for line in critic:
        text = line.strip()
        if not text or text in author_set:
            continue
        if any(quote in text for quote in usable):
            kept.append(text)
    return kept
