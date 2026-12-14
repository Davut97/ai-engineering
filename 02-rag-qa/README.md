# 02 RAG search

Search and answer over my own study notes.

## Pieces

1. Embeddings: turn text into vectors, compare them  (done)
2. Chunking: cut a document into passages  <- now
3. Search: store vectors, find the top 3
4. Answer: retrieved passages + question into the model
5. Evaluation: test questions, measure how often the right passage is found

## Setup

    ollama pull nomic-embed-text
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

## Run

    pytest                  # tests for similarity()
    python try_embed.py     # needs Ollama running
