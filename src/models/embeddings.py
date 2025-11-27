"""Embedding model management."""
from typing import List
from sentence_transformers import SentenceTransformer
from src.core.config import Config
from src.core.logger import setup_logger

logger = setup_logger(__name__)


class EmbeddingModel:
    """Singleton wrapper for embedding model."""

    _instance = None
    _model = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if self._model is None:
            logger.info(f"Loading embedding model: {Config.EMBEDDING_MODEL}")
            self._model = SentenceTransformer(Config.EMBEDDING_MODEL)

    def encode(self, texts: List[str]) -> List[List[float]]:
        """Encode texts to embeddings."""
        return self._model.encode(texts).tolist()

    def encode_single(self, text: str) -> List[float]:
        """Encode a single text to embedding."""
        return self._model.encode([text]).tolist()[0]
