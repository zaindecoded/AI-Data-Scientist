from __future__ import annotations

from typing import Any, Dict

from backend.app.agents.base_agent import BaseAgent


class ReportWriterAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="Report Writer Agent", role="Drafts a final narrative")

    def run(self, context: Dict[str, Any]) -> Dict[str, Any]:
        metrics = context.get("evaluation_metrics", {})
        report = (
            "This project demonstrates a multi-agent workflow for end-to-end tabular data science. "
            "The data was cleaned, exploratory analysis was performed, derived features were added, "
            "and the selected model was evaluated using test-set metrics. "
            f"The observed performance included accuracy {metrics.get('accuracy', 0):.3f}, "
            f"precision {metrics.get('precision', 0):.3f}, recall {metrics.get('recall', 0):.3f}, "
            f"and F1 {metrics.get('f1', 0):.3f}."
        )
        result = {
            "agent_name": self.name,
            "status": "completed",
            "summary": "A narrative report was generated from the execution pipeline.",
            "details": {"report": report},
        }
        context["report"] = report
        return result
