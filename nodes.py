from __future__ import annotations

from typing import Any, Callable, Dict, List

from app.agents.cleaning import CleaningAgent
from app.agents.eda import EDAAgent
from app.agents.evaluation import EvaluationAgent
from app.agents.explainability import ExplainabilityAgent
from app.agents.feature_engineering import FeatureEngineeringAgent
from app.agents.optimization import OptimizationAgent
from app.agents.problem_detection import ProblemDetectionAgent
from app.agents.reporting import ReportingAgent
from app.agents.training import TrainingAgent
from app.agents.validation import ValidationAgent


AGENT_REGISTRY: Dict[str, Callable[[Dict[str, Any]], Dict[str, Any]]] = {
    "validation": ValidationAgent().run,
    "cleaning": CleaningAgent().run,
    "eda": EDAAgent().run,
    "feature_engineering": FeatureEngineeringAgent().run,
    "problem_detection": ProblemDetectionAgent().run,
    "training": TrainingAgent().run,
    "optimization": OptimizationAgent().run,
    "evaluation": EvaluationAgent().run,
    "explainability": ExplainabilityAgent().run,
    "reporting": ReportingAgent().run,
}

DEFAULT_WORKFLOW: List[str] = [
    "validation",
    "cleaning",
    "eda",
    "feature_engineering",
    "problem_detection",
    "training",
    "optimization",
    "evaluation",
    "explainability",
    "reporting",
]
