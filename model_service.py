from __future__ import annotations

from typing import Any, Dict


class ModelService:
    def __init__(self):
        self.models = []

    def register_model(self, name: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        model = {"name": name, **payload}
        self.models.append(model)
        return model

    def list_models(self) -> list[Dict[str, Any]]:
        return self.models
