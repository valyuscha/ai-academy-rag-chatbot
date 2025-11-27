#!/usr/bin/env python
"""Chatbot launcher entry point."""
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.cli.launcher import ChatbotLauncher
from src.core.logger import setup_logger

logger = setup_logger(__name__)

if __name__ == "__main__":
    try:
        launcher = ChatbotLauncher()
        launcher.launch()
    except Exception as e:
        logger.error(f"Failed to launch chatbot: {e}")
        print(f"Failed to launch chatbot: {e}")
