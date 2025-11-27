"""Document processing utilities."""
from typing import List
from pathlib import Path
import PyPDF2
from src.core.config import Config
from src.core.logger import setup_logger

logger = setup_logger(__name__)


class DocumentProcessor:
    """Handles document extraction and chunking."""

    @staticmethod
    def extract_text_from_pdf(pdf_path: Path) -> str:
        """Extract text from PDF file with page markers."""
        try:
            text = ""
            with open(pdf_path, "rb") as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page_num, page in enumerate(pdf_reader.pages, 1):
                    page_text = page.extract_text()
                    text += f"--- PAGE {page_num} ---\n{page_text}\n\n"
            logger.info(f"Extracted text from {pdf_path.name}")
            return text
        except Exception as e:
            logger.error(f"Failed to extract text from {pdf_path}: {e}")
            raise

    @staticmethod
    def read_transcript_file(txt_path: Path) -> str:
        """Read transcript text file."""
        try:
            with open(txt_path, "r", encoding="utf-8") as file:
                content = file.read()
            logger.info(f"Read transcript from {txt_path.name}")
            return content
        except Exception as e:
            logger.error(f"Failed to read transcript {txt_path}: {e}")
            raise

    @staticmethod
    def chunk_text(
        text: str, chunk_size: int = Config.CHUNK_SIZE, overlap: int = Config.CHUNK_OVERLAP
    ) -> List[str]:
        """Split text into overlapping chunks."""
        words = text.split()
        chunks = []

        for i in range(0, len(words), chunk_size - overlap):
            chunk = " ".join(words[i : i + chunk_size])
            chunks.append(chunk)

            if i + chunk_size >= len(words):
                break

        logger.debug(f"Created {len(chunks)} chunks from text")
        return chunks
