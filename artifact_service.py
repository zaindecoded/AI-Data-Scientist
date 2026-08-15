from __future__ import annotations

from pathlib import Path
from typing import Any, Dict


class ArtifactService:
    def __init__(self, root: str = "artifacts"):
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)

    def store(self, folder: str, filename: str, content: str) -> str:
        target_dir = self.root / folder
        target_dir.mkdir(parents=True, exist_ok=True)
        target_file = target_dir / filename
        target_file.write_text(content, encoding="utf-8")
        return str(target_file)
