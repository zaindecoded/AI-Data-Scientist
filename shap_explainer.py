from __future__ import annotations

from typing import Any, Dict


class SHAPExplainer:
    def __init__(self):
        self.model = None

    def explain(self, model: Any, X: Any) -> Dict[str, Any]:
        return {"model": model, "rows": len(X) if hasattr(X, '__len__') else 0, "top_features": []}
