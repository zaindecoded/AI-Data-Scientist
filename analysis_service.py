from __future__ import annotations

from typing import Any, Dict


class AnalysisService:
    def __init__(self):
        self.history = []

    def create_analysis(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        analysis = {"id": len(self.history) + 1, **payload}
        self.history.append(analysis)
        return analysis

    def list_analyses(self) -> list[Dict[str, Any]]:
        return self.history
