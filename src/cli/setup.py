"""Setup script for RAG Chatbot."""
import subprocess
import sys
from src.core.config import Config
from src.core.logger import setup_logger

logger = setup_logger(__name__)


class SetupManager:
    """Manages setup and configuration of RAG Chatbot."""

    @staticmethod
    def check_files() -> tuple[bool, bool]:
        """Check for video and PDF files in data folder."""
        Config.DATA_FOLDER.mkdir(exist_ok=True)

        video_files = []
        for ext in Config.VIDEO_EXTENSIONS:
            video_files.extend(Config.DATA_FOLDER.glob(f"*{ext}"))

        pdf_files = list(Config.DATA_FOLDER.glob("*.pdf"))

        return bool(video_files), bool(pdf_files)

    @staticmethod
    def run_script(script_name: str) -> bool:
        """Run a Python script."""
        try:
            logger.info(f"Running {script_name}...")
            subprocess.run([sys.executable, script_name], check=True)
            return True
        except subprocess.CalledProcessError as e:
            logger.error(f"Error running {script_name}: {e}")
            print(f"Error running {script_name}: {e}")
            return False

    def setup(self) -> bool:
        """Run full setup process."""
        print("RAG Chatbot Configuration")
        print("=" * 25)

        # Check for files
        has_videos, has_pdfs = self.check_files()

        if not has_videos and not has_pdfs:
            print("No video or PDF files found in data/ folder.")
            print("Please add your files to the data/ folder and run again.")
            return False

        # Process videos if they exist
        if has_videos:
            video_count = sum(
                len(list(Config.DATA_FOLDER.glob(f"*{ext}")))
                for ext in Config.VIDEO_EXTENSIONS
            )
            print(f"Found {video_count} video file(s). Processing...")

            if not self.run_script("scripts/transcribe.py"):
                logger.warning("Video transcription failed, continuing with PDFs...")

        # Create vector database
        print("\nCreating knowledge base...")
        if self.run_script("scripts/build_kb.py"):
            print("\n✓ Configuration complete!")
            return True
        else:
            print("\n✗ Configuration failed!")
            return False
