"""Launcher script for RAG Chatbot."""
from pathlib import Path
from src.core.config import Config
from src.core.logger import setup_logger

logger = setup_logger(__name__)


class ChatbotLauncher:
    """Manages chatbot startup."""

    @staticmethod
    def check_database() -> bool:
        """Check if vector database exists."""
        db_path = Path(Config.CHROMA_DB_PATH)
        return db_path.exists() and db_path.is_dir()

    def launch(self) -> None:
        """Launch the chatbot."""
        from src.cli.chatbot import RAGChatbot

        # Check if database exists
        if not self.check_database():
            print("Vector database not found.")
            print("Please run 'python scripts/setup.py' first to create the knowledge base.")
            return

        print("Starting RAG Chatbot...")
        try:
            chatbot = RAGChatbot()
            chatbot.run()
        except KeyboardInterrupt:
            print("\nChatbot stopped.")
        except Exception as e:
            logger.error(f"Error running chatbot: {e}")
            print(f"Error running chatbot: {e}")
