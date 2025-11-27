#!/usr/bin/env python
"""Video transcription entry point."""
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.processing.video_transcriber import VideoTranscriber
from src.core.logger import setup_logger

logger = setup_logger(__name__)

if __name__ == "__main__":
    try:
        transcriber = VideoTranscriber()
        transcriber.transcribe_all()
    except Exception as e:
        logger.error(f"Transcription failed: {e}")
        print(f"Error: {e}")
