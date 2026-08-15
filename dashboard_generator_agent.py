from __future__ import annotations

from typing import Any, Dict

from backend.app.agents.base_agent import BaseAgent


class DashboardGeneratorAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="Dashboard Generator", role="Builds the summary dashboard")

    def run(self, context: Dict[str, Any]) -> Dict[str, Any]:
        dashboard = {
            "title": "Multi-Agent Data Science Dashboard",
            "summary": "A compact view of dataset health, feature quality, and model performance.",
            "metrics": context.get("evaluation_metrics", {}),
            "top_features": context.get("feature_importance", {}),
        }
        result = {
            "agent_name": self.name,
            "status": "completed",
            "summary": "Dashboard summary object created for visualization and downstream reporting.",
            "details": dashboard,
        }
        context["dashboard"] = dashboard
        return result
