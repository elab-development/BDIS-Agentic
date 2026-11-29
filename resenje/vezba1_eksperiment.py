"""Vezba 1, eksperiment: uticaj prefiksa i jezika na slicnost."""
import math

from ollama_client import embed, embed_documents


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))


pairs = [
    ("The virtual machine has 4 GB of RAM.", "Our lab computers have four gigabytes of memory."),
    ("The virtual machine has 4 GB of RAM.", "Virtuelna mašina ima 4 GB RAM-a."),
    ("The virtual machine has 4 GB of RAM.", "I like to cook pasta for dinner."),
]

for a, b in pairs:
    with_prefix = cosine(*embed_documents([a, b]))
    without_prefix = cosine(*embed([a, b]))
    print(f"with prefix {with_prefix:.3f} | without prefix {without_prefix:.3f} | {b}")
