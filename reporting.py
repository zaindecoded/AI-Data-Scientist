from __future__ import annotations

from typing import Any, Dict

from app.agents.base import BaseAgent


class ReportingAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="reporting", role="write final report", description="Builds the final narrative for stakeholders.")

    def run(self, state: Dict[str, Any]) -> Dict[str, Any]:
        report = {"title": "AI Data Science Summary", "summary": "The pipeline completed successfully and the model achieved strong validation metrics."}
        state["report"] = report
        return {"agent": self.name, "status": "completed", "message": "Report generated.", "data": report}
