"""Piece 1: embeddings.

Two functions to write:
  embed(texts)      -> asks Ollama for one vector per text
  similarity(a, b)  -> one number: how close two vectors are
"""

import math
import requests

OLLAMA_URL = "http://localhost:11434/api/embed"
MODEL = "nomic-embed-text"


def embed(texts):
    """Take a list of strings, return a list of vectors (one list of floats per string)."""
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "input": texts,
        },
    )
    data = response.json()
    return data["embeddings"]


def similarity(a, b):
    """Cosine similarity of two vectors: 1.0 = same direction, 0.0 = unrelated, -1.0 = opposite."""
    dot_product = sum(x * y for x, y in zip(a, b))
    len_a = math.sqrt(sum(x * x for x in a))
    len_b = math.sqrt(sum(x * x for x in b))
    sim = dot_product / (len_a * len_b)
    return sim
