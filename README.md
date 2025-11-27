# RAG Chatbot

An educational Retrieval-Augmented Generation (RAG) chatbot project that demonstrates how to process **both PDF documents and video files** to build a unified knowledge base for answering questions.

> **Note**: This is a homework/learning project showcasing RAG implementation with modern Python practices.
> 
> **Key Feature**: The chatbot combines information from both PDFs and video transcripts into a single searchable knowledge base.

## Features

- 📄 **PDF Processing** - Extracts text from PDFs with page tracking
- 🎥 **Video Transcription** - Converts videos to text using Whisper
- 🔗 **Unified Knowledge Base** - Combines PDFs and video transcripts into one searchable database
- 🔍 **Semantic Search** - Finds relevant information using sentence transformers
- 🤖 **GPT-4 Answers** - Generates contextual answers from combined sources
- 📦 **Modular Architecture** - Clean, maintainable code structure
- 🪵 **Comprehensive Logging** - Tracks all operations

## Quick Start

### 1. Installation

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

### 2. Add Documents

Place your PDF files and/or video files in the `data/` folder. The system will:
- Extract text from PDFs
- Transcribe videos to text
- Combine everything into one knowledge base

### 3. Setup & Run

```bash
# Process ALL documents (PDFs + videos) and build unified knowledge base
npm run setup
# or: make setup
# or: python scripts/setup.py

# Start the chatbot (queries both PDF and video content)
npm start
# or: make start
# or: python scripts/start.py
```

## Project Structure

```
rag-chatbot/
├── src/                    # Source code
│   ├── core/              # Configuration & logging
│   ├── models/            # AI models (embeddings, LLM)
│   ├── database/          # Vector database operations
│   ├── processing/        # Document & video processing
│   ├── rag/              # RAG pipeline
│   └── cli/              # CLI applications
├── scripts/               # Entry point scripts
├── data/                  # Your documents
└── chroma_db/            # Vector database (auto-generated)
```

## Configuration

Edit `src/core/config.py` to customize:
- Embedding model
- LLM model and parameters
- Chunk size and overlap
- Number of retrieved documents

## How It Works

1. **Ingest**: Place PDFs and videos in `data/` folder
2. **Process**: 
   - PDFs → Extract text with page numbers
   - Videos → Transcribe to text using Whisper
3. **Chunk**: Split all text into overlapping chunks
4. **Embed**: Convert chunks to vector embeddings
5. **Store**: Save in ChromaDB vector database
6. **Query**: User asks a question
7. **Retrieve**: Find relevant chunks from BOTH PDFs and videos
8. **Generate**: GPT-4 creates answer using combined context

## Sample Questions

Ask questions about content from BOTH your PDFs and videos:
- "What are the main stages of the RAG pipeline?"
- "Why is hybrid search better than vector-only search?"
- "What are the different chunking strategies?"
- "What are RAG real world use cases?"

The chatbot will search through all sources to find the answer!

## What This Project Demonstrates

### Technical Concepts
- ✅ RAG (Retrieval-Augmented Generation) pipeline
- ✅ **Multi-source knowledge base** (PDFs + videos combined)
- ✅ Vector database operations with ChromaDB
- ✅ Semantic search using embeddings
- ✅ Document processing and chunking strategies
- ✅ LLM integration (GPT-4)
- ✅ Video transcription (Whisper)

### Software Engineering
- ✅ Modular Python package structure
- ✅ Type hints and proper documentation
- ✅ Error handling and logging
- ✅ Design patterns (Singleton, Facade, Builder)
- ✅ Configuration management
- ✅ Professional project organization

## Technology Stack

- **Language**: Python 3.8+
- **Vector DB**: ChromaDB
- **Embeddings**: sentence-transformers (all-MiniLM-L6-v2)
- **LLM**: OpenAI GPT-4
- **Transcription**: OpenAI Whisper
- **PDF Processing**: PyPDF2
