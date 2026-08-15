from __future__ import annotations

from typing import Any, Dict


class CheckpointManager:
    def __init__(self):
        self.checkpoints: Dict[str, Dict[str, Any]] = {}

    def save(self, key: str, state: Dict[str, Any]) -> None:
        self.checkpoints[key] = state

    def load(self, key: str) -> Dict[str, Any]:
        return self.checkpoints.get(key, {})
