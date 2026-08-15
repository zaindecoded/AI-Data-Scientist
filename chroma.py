from __future__ import annotations

from app.vectorstore.base import VectorStoreBase


class ChromaVectorStore(VectorStoreBase):
    def __init__(self):
        super().__init__()
