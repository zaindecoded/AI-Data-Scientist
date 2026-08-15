from __future__ import annotations

from typing import Any, Dict

from app.agents.base import BaseAgent


class EDAAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="eda", role="explore data", description="Summarizes distributions and anomalies.")

    def run(self, state: Dict[str, Any]) -> Dict[str, Any]:
        dataset = state.get("cleaned_dataset", [])
        summary = {"rows": len(dataset), "columns": 0 if not dataset else len(dataset[0])}
        state["eda"] = summary
        return {"agent": self.name, "status": "completed", "message": "EDA complete.", "data": summary}
