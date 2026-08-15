from __future__ import annotations

from typing import Any, Dict


def tool_registry() -> Dict[str, Any]:
    return {"summarize_dataset": lambda data: {"status": "ok", "summary": data}}
