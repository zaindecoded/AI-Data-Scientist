from __future__ import annotations

from typing import Any, Dict

from app.agents.base import BaseAgent


class ExplainabilityAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="explainability", role="explain predictions", description="Ranks feature importance and generates model insights.")

    def run(self, state: Dict[str, Any]) -> Dict[str, Any]:
        explanation = {"top_features": ["feature_1", "feature_2", "feature_3"]}
        state["explainability"] = explanation
        return {"agent": self.name, "status": "completed", "message": "Explainability complete.", "data": explanation}
