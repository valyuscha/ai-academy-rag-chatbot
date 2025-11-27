"""Document retrieval logic."""
import re
from typing import List, Tuple
from src.database.vector_db import VectorDatabase
from src.models.embeddings import EmbeddingModel
from src.core.config import Config
from src.core.logger import setup_logger

logger = setup_logger(__name__)


class DocumentRetriever:
    """Handles document retrieval from vector database."""

    def __init__(self):
        self.db = VectorDatabase()
        self.embedder = EmbeddingModel()

    def retrieve(
        self, query: str, top_k: int = Config.TOP_K_RESULTS
    ) -> Tuple[List[str], List[str]]:
        """Retrieve relevant documents for query."""
        query_embedding = self.embedder.encode_single(query)
        documents, ids = self.db.query(query_embedding, n_results=top_k)

        # Flatten results
        flat_docs = [item for sublist in documents for item in sublist]
        flat_ids = [item for sublist in ids for item in sublist]

        logger.info(f"Retrieved {len(flat_docs)} documents for query")
        return flat_docs, flat_ids

    @staticmethod
    def display_retrieved_chunks(documents: List[str], ids: List[str]) -> None:
        """Display retrieved chunks with metadata."""
        print("\n--- Retrieved Chunks ---")
        page_pattern = r"--- PAGE (\d+) ---"

        if not documents:
            print("No relevant context found.")
            return

        for doc, id_ in zip(documents, ids):
            chunk_number = id_.replace("chunk_", "")
            match = re.search(page_pattern, doc)
            page = match.group(1) if match else "UNKNOWN"
            print(f"--- CHUNK {chunk_number} — PAGE {page} ---")

    @staticmethod
    def prepare_context(
        documents: List[str], max_length: int = Config.MAX_CONTEXT_LENGTH
    ) -> str:
        """Prepare context text with length limit."""
        context_text = "\n\n".join(documents)

        if len(context_text) > max_length:
            context_text = context_text[:max_length] + "..."
            logger.warning(f"Context truncated to {max_length} characters")

        return context_text
