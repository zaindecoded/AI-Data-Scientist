from pydantic import BaseModel, Field


class EvaluationResult(BaseModel):
    accuracy: float = Field(default=0.0)
    f1: float = Field(default=0.0)
    roc_auc: float = Field(default=0.0)
