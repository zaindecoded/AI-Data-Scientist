from __future__ import annotations

from typing import Any, Dict


class OptunaRunner:
    def __init__(self):
        self.study = None

    def run(self, objective: Any) -> Dict[str, Any]:
        return {"status": "study_created", "objective": str(objective), "best_params": {}}
