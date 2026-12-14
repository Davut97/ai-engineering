"""Run this once embed() and similarity() work: python try_embed.py"""

from embed import embed, similarity

SENTENCES = [
    "The database is the source of truth for every message.",
    "All messages are stored permanently in the main data store.",
    "Redis pub/sub delivers a message to users who are online right now.",
    "A phone that was offline asks for everything after its last message.",
    "The best way to cook rice is with a lid on the pot.",
]

embeddings = embed(SENTENCES)

for number, sentence in enumerate(SENTENCES):
    print(number, sentence)
print()

for i in range(len(embeddings)):
    for j in range(i + 1, len(embeddings)):
        score = similarity(embeddings[i], embeddings[j])
        print(i, j, round(score, 2))
