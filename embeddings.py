from __future__ import annotations


def embed_text(text: str) -> list[float]:
    return [float(ord(ch)) for ch in text[:32]]
