from __future__ import annotations

from pathlib import Path
from typing import Any, Dict

import pandas as pd


class DatasetService:
    def __init__(self, base_dir: str = "data"):
        self.base_dir = Path(base_dir)
        self.base_dir.mkdir(parents=True, exist_ok=True)

    def load_csv(self, file_path: str) -> pd.DataFrame:
        return pd.read_csv(file_path)

    def save_dataset(self, frame: pd.DataFrame, filename: str) -> str:
        destination = self.base_dir / filename
        frame.to_csv(destination, index=False)
        return str(destination)

    def summarize(self, frame: pd.DataFrame) -> Dict[str, Any]:
        return {
            "rows": int(len(frame)),
            "columns": int(len(frame.columns)),
            "dtypes": {col: str(dtype) for col, dtype in frame.dtypes.items()},
            "missing_values": {str(col): int(val) for col, val in frame.isna().sum().items() if val > 0},
        }
