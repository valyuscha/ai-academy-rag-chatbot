"""Test that all modules can be imported correctly."""
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))


def test_core_imports():
    """Test core module imports."""
    from src.core.config import Config
    from src.core.logger import setup_logger
    
    assert Config is not None
    assert setup_logger is not None
    print("✓ Core imports successful")


def test_models_imports():
    """Test models module imports."""
    from src.models.embeddings import EmbeddingModel
    from src.models.llm_client import LLMClient
    
    assert EmbeddingModel is not None
    assert LLMClient is not None
    print("✓ Models imports successful")


def test_database_imports():
    """Test database module imports."""
    from src.database.vector_db import VectorDatabase
    
    assert VectorDatabase is not None
    print("✓ Database imports successful")


def test_processing_imports():
    """Test processing module imports."""
    from src.processing.document_processor import DocumentProcessor
    from src.processing.video_transcriber import VideoTranscriber
    
    assert DocumentProcessor is not None
    assert VideoTranscriber is not None
    print("✓ Processing imports successful")


def test_rag_imports():
    """Test RAG module imports."""
    from src.rag.retriever import DocumentRetriever
    from src.rag.knowledge_base import KnowledgeBaseBuilder
    
    assert DocumentRetriever is not None
    assert KnowledgeBaseBuilder is not None
    print("✓ RAG imports successful")


def test_cli_imports():
    """Test CLI module imports."""
    from src.cli.chatbot import RAGChatbot
    from src.cli.launcher import ChatbotLauncher
    from src.cli.setup import SetupManager
    
    assert RAGChatbot is not None
    assert ChatbotLauncher is not None
    assert SetupManager is not None
    print("✓ CLI imports successful")


if __name__ == "__main__":
    print("Testing module imports...\n")
    
    try:
        test_core_imports()
        test_models_imports()
        test_database_imports()
        test_processing_imports()
        test_rag_imports()
        test_cli_imports()
        
        print("\n✓ All imports successful!")
    except Exception as e:
        print(f"\n✗ Import test failed: {e}")
        sys.exit(1)
