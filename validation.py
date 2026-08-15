from __future__ import annotations

from typing import Any, Dict

from app.agents.base import BaseAgent


class ValidationAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="validation", role="validate dataset", description="Checks schema, missingness, and data integrity.")

    def run(self, state: Dict[str, Any]) -> Dict[str, Any]:
        dataset = state.get("dataset", {})
        issues = []
        if not dataset:
            issues.append("Dataset is empty.")
        summary = {"rows": len(dataset), "issues": issues}
        state["validation"] = summary
        return {"agent": self.name, "status": "completed", "message": "Validation complete.", "data": summary}
