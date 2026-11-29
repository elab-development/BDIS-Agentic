"""Vezba 1: embeddings i kosinusna slicnost."""
import math

from ollama_client import embed_documents

sentences = [
    "The virtual machine has 4 GB of RAM.",
    "Our lab computers have four gigabytes of memory.",
    "Homework is due on 4 December.",
    "The submission deadline for the first assignment is early December.",
    "Chroma stores embeddings and finds the nearest ones.",
    "A vector database searches for similar vectors.",
    "I like to cook pasta for dinner.",
]

vectors = embed_documents(sentences)
print(f"{len(vectors)} vectors, dimension {len(vectors[0])}")
print("first 5 numbers of the first vector:", [round(x, 4) for x in vectors[0][:5]])


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    return dot / (norm_a * norm_b)


print("\nClosest sentence for every sentence:")
for i, sentence in enumerate(sentences):
    score, j = max((cosine(vectors[i], vectors[j]), j) for j in range(len(sentences)) if j != i)
    print(f"- {sentence}\n    -> {sentences[j]}  (similarity {score:.3f})")
