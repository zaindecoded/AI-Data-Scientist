from __future__ import annotations

from app.vectorstore.base import VectorStoreBase


class Retriever:
    def __init__(self, store: VectorStoreBase | None = None):
        self.store = store or VectorStoreBase()

    def retrieve(self, query: str, limit: int = 5):
        return self.store.search(query, limit=limit)
