from __future__ import annotations

from typing import Any, Dict


def route_by_problem_type(state: Dict[str, Any]) -> str:
    problem = state.get("problem_type", "classification")
    routing_map = {
        "classification": "training",
        "regression": "training",
        "clustering": "training",
    }
    return routing_map.get(problem.lower(), "training")
