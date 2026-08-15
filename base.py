from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, Optional


@dataclass
class BaseAgent:
    name: str
    role: str
    description: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)

    def run(self, state: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "agent": self.name,
            "status": "completed",
            "message": f"{self.role} ran successfully.",
            "data": state,
        }
