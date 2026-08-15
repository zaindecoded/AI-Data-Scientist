from __future__ import annotations


def r2_score(y_true, y_pred):
    if not y_true:
        return 0.0
    mse = sum((a - b) ** 2 for a, b in zip(y_true, y_pred)) / len(y_true)
    y_mean = sum(y_true) / len(y_true)
    baseline = sum((a - y_mean) ** 2 for a in y_true) / len(y_true)
    if baseline == 0:
        return 1.0 if mse == 0 else 0.0
    return 1.0 - (mse / baseline)
