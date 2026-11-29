"""Prikazuje kako se jedan dokument deli na chunkove (bez poziva Ollami)."""
import argparse
import pathlib

from chunking import chunk_document
from config import CHUNK_OVERLAP, CHUNK_WORDS

parser = argparse.ArgumentParser(description="Show the chunks of one document.")
parser.add_argument("file")
parser.add_argument("--chunk-words", type=int, default=CHUNK_WORDS)
parser.add_argument("--overlap", type=int, default=CHUNK_OVERLAP)
args = parser.parse_args()

text = pathlib.Path(args.file).read_text(encoding="utf-8")
chunks = chunk_document(text, args.chunk_words, args.overlap)
print(f"{args.file}: {len(chunks)} chunks (max {args.chunk_words} words, overlap {args.overlap})\n")
for i, chunk in enumerate(chunks):
    print(f"--- chunk {i} | section: {chunk['section']} | {len(chunk['text'].split())} words")
    print(chunk["text"])
    print()
