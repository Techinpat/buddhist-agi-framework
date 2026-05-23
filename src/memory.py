"""สัญญาขันธ์ — episodic memory backed by ChromaDB."""

from __future__ import annotations

import hashlib
import time

import chromadb
import structlog
from sentence_transformers import SentenceTransformer

from src.config import Config

log = structlog.get_logger()


class EpisodicMemory:
    """Stores past contacts and actions; retrieves by semantic similarity (สัญญา)."""

    def __init__(self, config: Config) -> None:
        self._embedder = SentenceTransformer(config.embedding_model)
        self._client = chromadb.PersistentClient(path=config.chroma_path)
        self._collection = self._client.get_or_create_collection(
            "sanna_memory",
            metadata={"description": "Buddhist Agent episodic memory"},
        )

    def recall(self, query: str, k: int = 3) -> list[str]:
        """Retrieve top-k most relevant past experiences."""
        if not query.strip():
            return []
        try:
            embedding = self._embedder.encode(query).tolist()
            results = self._collection.query(query_embeddings=[embedding], n_results=k)
            docs = results.get("documents") or [[]]
            return docs[0] if docs else []
        except Exception as e:
            log.warning("memory.recall.failed", error=str(e))
            return []

    def store(self, experience: str, metadata: dict | None = None) -> str:
        """Store an experience. Returns its ID. Idempotent via content hash."""
        doc_id = hashlib.sha256(experience.encode()).hexdigest()[:16]
        try:
            embedding = self._embedder.encode(experience).tolist()
            self._collection.upsert(
                embeddings=[embedding],
                documents=[experience],
                metadatas=[{"ts": time.time(), **(metadata or {})}],
                ids=[doc_id],
            )
            return doc_id
        except Exception as e:
            log.warning("memory.store.failed", error=str(e))
            return ""

    def count(self) -> int:
        try:
            return self._collection.count()
        except Exception:
            return 0
