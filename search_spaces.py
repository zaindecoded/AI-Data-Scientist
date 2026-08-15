from __future__ import annotations

from typing import Any, Dict


def default_search_space() -> Dict[str, Any]:
    return {
        "learning_rate": [0.01, 0.05, 0.1],
        "max_depth": [3, 5, 8],
        "n_estimators": [50, 100, 200],
    }
