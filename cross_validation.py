from __future__ import annotations

from typing import Any, Iterable


def cross_validate(model: Any, X: Iterable, y: Iterable, cv: int = 3):
    return {"model": model, "cv": cv, "n_samples": len(list(X)) if hasattr(X, '__len__') else 0, "status": "simulated"}
