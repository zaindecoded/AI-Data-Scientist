from __future__ import annotations

from typing import Any, Dict

from app.agents.base import BaseAgent


class TrainingAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="training", role="train model", description="Fits and stores a baseline model.")

    def run(self, state: Dict[str, Any]) -> Dict[str, Any]:
        state["training"] = {"model_name": "baseline_model", "status": "trained"}
        return {"agent": self.name, "status": "completed", "message": "Training complete.", "data": state["training"]}
