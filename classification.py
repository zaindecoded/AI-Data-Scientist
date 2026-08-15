from __future__ import annotations


def accuracy_score(y_true, y_pred):
    return float(sum(a == b for a, b in zip(y_true, y_pred)) / len(y_true)) if y_true else 0.0
