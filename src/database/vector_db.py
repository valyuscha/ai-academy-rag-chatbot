"""ChromaDB database management."""
from typing import List, Tuple
import chromadb
from chromadb.api.models.Collection import Collection
from src.core.config import Config
from src.core.logger import setup_logger

logger = setup_logger(__name__)


class VectorDatabase:
    """Manages ChromaDB vector database operations."""

    def __init__(self):
        self.client = chromadb.PersistentClient(path=Config.CHROMA_DB_PATH)

    def get_collection(self) -> Collection:
        """Get existing collection."""
        try:
            return self.client.get_collection(Config.COLLECTION_NAME)
        except Exception as e:
            logger.error(f"Failed to get collection: {e}")
            raise

    def create_collection(self, reset: bool = False) -> Collection:
        """Create new collection, optionally deleting existing one."""
        if reset:
            try:
                self.client.delete_collection(Config.COLLECTION_NAME)
                logger.info(f"Deleted existing collection: {Config.COLLECTION_NAME}")
            except Exception:
                pass

        collection = self.client.create_collection(Config.COLLECTION_NAME)
        logger.info(f"Created collection: {Config.COLLECTION_NAME}")
        return collection

    def add_documents(
        self, documents: List[str], embeddings: List[List[float]], ids: List[str]
    ) -> None:
        """Add documents to collection."""
        collection = self.get_collection()
        collection.add(documents=documents, embeddings=embeddings, ids=ids)
        logger.info(f"Added {len(documents)} documents to database")

    def query(
        self, query_embedding: List[float], n_results: int = Config.TOP_K_RESULTS
    ) -> Tuple[List[List[str]], List[List[str]]]:
        """Query collection with embedding."""
        collection = self.get_collection()
        results = collection.query(
            query_embeddings=[query_embedding], n_results=n_results
        )
        return results["documents"], results["ids"]
