#!/usr/bin/env python
"""Setup entry point."""
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.cli.setup import SetupManager
from src.core.logger import setup_logger

logger = setup_logger(__name__)

if __name__ == "__main__":
    try:
        manager = SetupManager()
        success = manager.setup()
        sys.exit(0 if success else 1)
    except Exception as e:
        logger.error(f"Setup failed: {e}")
        print(f"Setup failed: {e}")
        sys.exit(1)
