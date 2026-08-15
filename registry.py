from __future__ import annotations

from app.ml.models.classification import ClassificationModelRegistry
from app.ml.models.clustering import ClusteringModelRegistry
from app.ml.models.regression import RegressionModelRegistry


class ModelRegistry:
    def __init__(self):
        self.classification = ClassificationModelRegistry()
        self.regression = RegressionModelRegistry()
        self.clustering = ClusteringModelRegistry()
