from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List


@dataclass
class AgentState:
    dataset: Dict[str, Any] = field(default_factory=dict)
    cleaned_dataset: Any = None
    eda: Dict[str, Any] = field(default_factory=dict)
    feature_engineering: Dict[str, Any] = field(default_factory=dict)
    problem_type: str = "classification"
    training: Dict[str, Any] = field(default_factory=dict)
    optimization: Dict[str, Any] = field(default_factory=dict)
    evaluation: Dict[str, Any] = field(default_factory=dict)
    explainability: Dict[str, Any] = field(default_factory=dict)
    report: Dict[str, Any] = field(default_factory=dict)
    chat: Dict[str, Any] = field(default_factory=dict)
    validation: Dict[str, Any] = field(default_factory=dict)
    artifacts: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "dataset": self.dataset,
            "cleaned_dataset": self.cleaned_dataset,
            "eda": self.eda,
            "feature_engineering": self.feature_engineering,
            "problem_type": self.problem_type,
            "training": self.training,
            "optimization": self.optimization,
            "evaluation": self.evaluation,
            "explainability": self.explainability,
            "report": self.report,
            "chat": self.chat,
            "validation": self.validation,
            "artifacts": self.artifacts,
        }
