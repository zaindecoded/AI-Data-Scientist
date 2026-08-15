from __future__ import annotations

from typing import Any, Dict, List

from app.orchestration.nodes import DEFAULT_WORKFLOW, AGENT_REGISTRY
from app.orchestration.state import AgentState


class AgentGraph:
    def __init__(self, workflow: List[str] | None = None):
        self.workflow = workflow or DEFAULT_WORKFLOW

    def run(self, state: Dict[str, Any]) -> Dict[str, Any]:
        agent_state = AgentState(**state)
        results = []
        for node_name in self.workflow:
            node_fn = AGENT_REGISTRY.get(node_name)
            if node_fn is None:
                continue
            result = node_fn(agent_state.to_dict())
            results.append(result)
            agent_state = AgentState(**agent_state.to_dict())
        return {"state": agent_state.to_dict(), "results": results}
