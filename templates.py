from __future__ import annotations


def default_report_template(title: str, summary: str) -> str:
    return f"# {title}\n\n{summary}\n"
