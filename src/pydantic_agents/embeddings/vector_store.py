"""
Vector Storage for Pydantic AI Embeddings.
"""

import httpx
import math
from typing import Any, List, Optional
from collections import defaultdict
from pydantic import BaseModel

from pydantic_agents import OPENAI_BASE_URL


class InMemoryVectorStore:
    """
    In-memory vector storage for embeddings.

    Provides basic vector operations:
    - Add vectors
    - Search by similarity
    - Delete vectors

    This is a simple fallback implementation. For production use,
    consider a dedicated vector database like Pinecone, Weaviate,
    or PostgreSQL with pgvector.
    """

    def __init__(self):
        """Initialize the vector store."""
        self._vectors: dict[str, list[float]] = {}
        self._metadata: dict[str, dict[str, Any]] = {}

    def add(self, id: str, vector: list[float], metadata: Optional[dict[str, Any]] = None) -> None:
        """
        Add a vector to the store.

        Args:
            id: Unique identifier for this vector
            vector: The embedding vector
            metadata: Optional metadata to store with the vector
        """
        self._vectors[id] = vector
        if metadata:
            self._metadata[id] = metadata

    def add_many(
        self,
        ids: list[str],
        vectors: list[list[float]],
        metadata: Optional[list[dict[str, Any]]] = None,
    ) -> None:
        """
        Add multiple vectors to the store.

        Args:
            ids: List of unique identifiers
            vectors: List of embedding vectors
            metadata: Optional list of metadata dicts
        """
        if metadata is None:
            metadata = [{}] * len(ids)

        for id, vector, meta in zip(ids, vectors, metadata):
            self.add(id, vector, meta)

    def search(
        self, query_vector: list[float], k: int = 5, threshold: Optional[float] = None
    ) -> list[tuple[str, float, dict[str, Any]]]:
        """
        Search for similar vectors using cosine similarity.

        Args:
            query_vector: Query embedding vector
            k: Number of results to return
            threshold: Minimum similarity threshold (0-1)

        Returns:
            List of (id, similarity, metadata) tuples sorted by similarity
        """
        similarities = []

        for id, vector in self._vectors.items():
            sim = self._cosine_similarity(query_vector, vector)
            if threshold is None or sim >= threshold:
                meta = self._metadata.get(id, {})
                similarities.append((id, sim, meta))

        # Sort by similarity (descending)
        similarities.sort(key=lambda x: x[1], reverse=True)

        return similarities[:k]

    def _cosine_similarity(self, vec1: list[float], vec2: list[float]) -> float:
        """
        Calculate cosine similarity between two vectors.

        Args:
            vec1: First vector
            vec2: Second vector

        Returns:
            Cosine similarity (range: -1 to 1)
        """
        dot_product = sum(a * b for a, b in zip(vec1, vec2))
        norm1 = math.sqrt(sum(a * a for a in vec1))
        norm2 = math.sqrt(sum(b * b for b in vec2))

        if norm1 == 0 or norm2 == 0:
            return 0.0

        return dot_product / (norm1 * norm2)

    def get(self, id: str) -> Optional[tuple[list[float], dict[str, Any]]]:
        """
        Get a vector by ID.

        Args:
            id: Vector ID

        Returns:
            Tuple of (vector, metadata) or None if not found
        """
        if id in self._vectors:
            vector = self._vectors[id]
            metadata = self._metadata.get(id, {})
            return vector, metadata
        return None

    def delete(self, id: str) -> bool:
        """
        Delete a vector by ID.

        Args:
            id: Vector ID

        Returns:
            True if deleted, False if not found
        """
        if id in self._vectors:
            del self._vectors[id]
            if id in self._metadata:
                del self._metadata[id]
            return True
        return False

    def clear(self) -> None:
        """Clear all vectors from the store."""
        self._vectors.clear()
        self._metadata.clear()

    def __len__(self) -> int:
        """Return the number of vectors in the store."""
        return len(self._vectors)

    def ids(self) -> list[str]:
        """Return all vector IDs."""
        return list(self._vectors.keys())


class EmbedderConfig(BaseModel):
    """Configuration for embedding models."""

    model_name: str = "openai:text-embedding-3-small"
    dimensions: Optional[int] = None
    timeout: float = 60.0
    batch_size: int = 100


class Embedder(BaseModel):
    """
    Handles text embedding generation.

    Supports:
    - Single query embedding
    - Batch embedding
    - Embedding storage
    """

    config: EmbedderConfig = EmbedderConfig()

    async def embed_query(self, text: str) -> List[float]:
        """
        Generate an embedding for a single query.

        Args:
            text: Input text to embed

        Returns:
            List of embedding dimensions
        """
        api_key = self._get_api_key()

        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{OPENAI_BASE_URL}/v1/embeddings",
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": self.config.model_name,
                    "input": text,
                },
                timeout=self.config.timeout,
            )
            response.raise_for_status()

            result = response.json()
            return result["data"][0]["embedding"]

    async def embed_many(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for multiple texts.

        Args:
            texts: List of texts to embed

        Returns:
            List of embeddings (one per input)
        """
        all_embeddings = []

        for i in range(0, len(texts), self.config.batch_size):
            batch = texts[i : i + self.config.batch_size]
            embeddings = await self._embed_batch(batch)
            all_embeddings.extend(embeddings)

        return all_embeddings

    async def _embed_batch(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for a batch of texts.

        Args:
            texts: List of texts to embed

        Returns:
            List of embeddings
        """
        api_key = self._get_api_key()

        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{OPENAI_BASE_URL}/v1/embeddings",
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": self.config.model_name,
                    "input": texts,
                },
                timeout=self.config.timeout,
            )
            response.raise_for_status()

            result = response.json()
            return [data["embedding"] for data in result["data"]]

    def _get_api_key(self) -> str:
        """
        Get the API key from environment.

        Returns:
            API key string
        """
        import os

        return os.getenv("OPENAI_API_KEY", "")
