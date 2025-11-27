"""Knowledge base creation from documents."""
from typing import List, Tuple
from src.database.vector_db import VectorDatabase
from src.models.embeddings import EmbeddingModel
from src.processing.document_processor import DocumentProcessor
from src.core.config import Config
from src.core.logger import setup_logger

logger = setup_logger(__name__)


class KnowledgeBaseBuilder:
    """Builds vector database from documents."""

    def __init__(self):
        self.db = VectorDatabase()
        self.embedder = EmbeddingModel()
        self.processor = DocumentProcessor()

    def process_documents(self) -> Tuple[List[str], List[str]]:
        """Process all documents in data folder."""
        all_chunks = []
        all_ids = []
        chunk_id = 0

        # Process PDF files
        pdf_files = list(Config.DATA_FOLDER.glob("*.pdf"))
        for pdf_file in pdf_files:
            logger.info(f"Processing PDF: {pdf_file.name}")
            text = self.processor.extract_text_from_pdf(pdf_file)
            chunks = self.processor.chunk_text(text)

            for chunk in chunks:
                all_chunks.append(chunk)
                all_ids.append(f"chunk_{chunk_id}")
                chunk_id += 1

        # Process transcript files
        transcript_files = list(Config.DATA_FOLDER.glob("*_transcript.txt"))
        for transcript_file in transcript_files:
            logger.info(f"Processing transcript: {transcript_file.name}")
            text = self.processor.read_transcript_file(transcript_file)
            chunks = self.processor.chunk_text(text)

            for chunk in chunks:
                all_chunks.append(chunk)
                all_ids.append(f"chunk_{chunk_id}")
                chunk_id += 1

        return all_chunks, all_ids

    def build(self) -> None:
        """Build vector database from documents."""
        # Ensure data folder exists
        Config.DATA_FOLDER.mkdir(exist_ok=True)

        # Process documents
        chunks, ids = self.process_documents()

        if not chunks:
            logger.warning("No documents found to process")
            print("No documents found to process.")
            return

        # Create collection
        collection = self.db.create_collection(reset=True)

        # Generate embeddings
        logger.info("Generating embeddings...")
        embeddings = self.embedder.encode(chunks)

        # Add to database
        logger.info("Adding to vector database...")
        collection.add(documents=chunks, embeddings=embeddings, ids=ids)

        logger.info(f"Successfully created vector database with {len(chunks)} chunks")
        print(f"Successfully created vector database with {len(chunks)} chunks.")
