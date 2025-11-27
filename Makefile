.PHONY: help setup start test clean install

help:
	@echo "RAG Chatbot - Available Commands"
	@echo "================================="
	@echo "make install    - Install dependencies"
	@echo "make setup      - Setup and build knowledge base"
	@echo "make start      - Start the chatbot"
	@echo "make test       - Run tests"
	@echo "make clean      - Clean cache files"
	@echo "make transcribe - Transcribe videos only"
	@echo "make build-kb   - Build knowledge base only"

install:
	pip install -r requirements.txt

setup:
	python scripts/setup.py

start:
	python scripts/start.py

test:
	python tests/test_imports.py

transcribe:
	python scripts/transcribe.py

build-kb:
	python scripts/build_kb.py

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete 2>/dev/null || true
	find . -type f -name "*.pyo" -delete 2>/dev/null || true
	find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
	@echo "✓ Cache files cleaned"
