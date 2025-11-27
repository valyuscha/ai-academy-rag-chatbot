"""Video transcription using Whisper."""
from pathlib import Path
from typing import List
import whisper
from src.core.config import Config
from src.core.logger import setup_logger

logger = setup_logger(__name__)


class VideoTranscriber:
    """Transcribes video files using Whisper."""

    def __init__(self):
        self.model = None

    def load_model(self) -> None:
        """Load Whisper model."""
        try:
            logger.info(f"Loading Whisper model: {Config.WHISPER_MODEL}")
            self.model = whisper.load_model(Config.WHISPER_MODEL)
        except Exception as e:
            logger.error(f"Failed to load Whisper model: {e}")
            raise

    def find_video_files(self) -> List[Path]:
        """Find all video files in data folder."""
        video_files = []
        for ext in Config.VIDEO_EXTENSIONS:
            video_files.extend(Config.DATA_FOLDER.glob(f"*{ext}"))
        return video_files

    def transcribe_video(self, video_path: Path) -> str:
        """Transcribe a single video file."""
        if self.model is None:
            raise RuntimeError("Model not loaded. Call load_model() first.")

        logger.info(f"Transcribing {video_path.name}...")
        result = self.model.transcribe(str(video_path))
        return result["text"]

    def save_transcript(self, video_path: Path, transcript: str) -> None:
        """Save transcript to file."""
        transcript_file = Config.DATA_FOLDER / f"{video_path.stem}_transcript.txt"
        with open(transcript_file, "w", encoding="utf-8") as f:
            f.write(transcript)
        logger.info(f"Saved transcript: {transcript_file.name}")

    def transcribe_all(self) -> None:
        """Transcribe all video files in data folder."""
        # Ensure data folder exists
        Config.DATA_FOLDER.mkdir(exist_ok=True)

        # Find video files
        video_files = self.find_video_files()

        if not video_files:
            logger.warning("No video files found in data/ folder")
            print("No video files found in data/ folder.")
            return

        # Load model
        try:
            self.load_model()
        except Exception as e:
            print(f"Error loading Whisper model: {e}")
            print("Skipping video transcription.")
            return

        # Process each video
        for video_file in video_files:
            try:
                transcript = self.transcribe_video(video_file)
                self.save_transcript(video_file, transcript)
                print(f"✓ Transcribed: {video_file.name}")
            except Exception as e:
                logger.error(f"Failed to transcribe {video_file.name}: {e}")
                print(f"✗ Error transcribing {video_file.name}: {e}")
