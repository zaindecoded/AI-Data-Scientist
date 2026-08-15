from __future__ import annotations

from typing import Any, Dict

from app.agents.base import BaseAgent


class ProblemDetectionAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="problem_detection", role="detect problem type", description="Determines whether the task is classification, regression, or clustering.")

    def run(self, state: Dict[str, Any]) -> Dict[str, Any]:
        problem = state.get("problem_type", "classification")
        state["problem_type"] = problem
        return {"agent": self.name, "status": "completed", "message": "Problem type identified.", "data": {"problem_type": problem}}
