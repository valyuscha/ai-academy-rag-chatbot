#!/usr/bin/env python
"""Knowledge base builder entry point."""
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.rag.knowledge_base import KnowledgeBaseBuilder
from src.core.logger import setup_logger

logger = setup_logger(__name__)

if __name__ == "__main__":
    try:
        builder = KnowledgeBaseBuilder()
        builder.build()
    except Exception as e:
        logger.error(f"Failed to create knowledge base: {e}")
        print(f"Error: {e}")
