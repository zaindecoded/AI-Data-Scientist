from __future__ import annotations

from pathlib import Path


def save_feature_importance_plot(path: str, values: list[float]) -> str:
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("# Placeholder feature importance plot\n" + "\n".join(str(v) for v in values), encoding="utf-8")
    return str(output)
