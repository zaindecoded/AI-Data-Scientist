from __future__ import annotations

from typing import Any, Dict

from app.agents.base import BaseAgent


class CleaningAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="cleaning", role="clean dataset", description="Removes duplicates and handles nulls.")

    def run(self, state: Dict[str, Any]) -> Dict[str, Any]:
        dataset = state.get("dataset", [])
        cleaned = dataset
        if isinstance(dataset, list):
            cleaned = [row for row in dataset if row]
        state["cleaned_dataset"] = cleaned
        return {"agent": self.name, "status": "completed", "message": "Cleaning complete.", "data": {"rows": len(cleaned)}}
