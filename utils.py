from __future__ import annotations

from datetime import datetime
from pathlib import Path


def now_iso() -> str:
    return datetime.utcnow().isoformat()


def ensure_directory(path: str) -> Path:
    directory = Path(path)
    directory.mkdir(parents=True, exist_ok=True)
    return directory
