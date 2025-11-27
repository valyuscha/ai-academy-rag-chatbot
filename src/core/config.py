"""Configuration management for RAG Chatbot."""
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Application configuration."""

    # API Keys
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

    # Model Configuration
    EMBEDDING_MODEL = "all-MiniLM-L6-v2"
    LLM_MODEL = "gpt-4"
    LLM_MAX_TOKENS = 1000
    LLM_TEMPERATURE = 0.7

    # Database Configuration
    CHROMA_DB_PATH = "chroma_db"
    COLLECTION_NAME = "rag_collection"

    # Chunking Configuration
    CHUNK_SIZE = 500
    CHUNK_OVERLAP = 50

    # Retrieval Configuration
    TOP_K_RESULTS = 15
    MAX_CONTEXT_LENGTH = 8000

    # Paths
    DATA_FOLDER = Path("data")
    VIDEO_EXTENSIONS = [".mp4", ".avi", ".mov", ".mkv", ".wmv"]

    # Whisper Configuration
    WHISPER_MODEL = "base"

    @classmethod
    def validate(cls) -> bool:
        """Validate required configuration."""
        if not cls.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY not found in environment variables")
        return True
