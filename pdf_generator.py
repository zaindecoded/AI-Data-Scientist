from __future__ import annotations

from pathlib import Path


def create_pdf_report(path: str, contents: str) -> str:
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(contents, encoding="utf-8")
    return str(output)
