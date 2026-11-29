"""Vezba 2: vektorska baza (Chroma) - upis, pretraga i filtriranje po metapodacima."""
import chromadb

from ollama_client import embed_documents, embed_query

client = chromadb.PersistentClient(path="chroma_demo")  # baza se cuva u folderu chroma_demo
try:
    client.delete_collection("demo")  # pocni cist pri svakom pokretanju vezbe
except Exception:
    pass
collection = client.create_collection("demo", metadata={"hnsw:space": "cosine"})

notes = [
    ("n1", "The lab virtual machine has 4 GB of RAM and no GPU.", {"topic": "lab"}),
    ("n2", "Homework 1 is due on 4 December at 23:59.", {"topic": "deadlines"}),
    ("n3", "Late homework loses 10 percent of its points per day.", {"topic": "deadlines"}),
    ("n4", "Ollama runs language models on the local computer.", {"topic": "tools"}),
    ("n5", "Chroma is a vector database that runs inside the Python process.", {"topic": "tools"}),
    ("n6", "Labs are mandatory, at least 10 of 12 must be attended.", {"topic": "rules"}),
]

collection.add(
    ids=[n[0] for n in notes],
    documents=[n[1] for n in notes],
    embeddings=embed_documents([n[1] for n in notes]),
    metadatas=[n[2] for n in notes],
)
print("stored items:", collection.count())


def search(question, n=2, where=None):
    result = collection.query(
        query_embeddings=[embed_query(question)],
        n_results=n,
        where=where,
        include=["documents", "metadatas", "distances"],
    )
    print(f"\nQuestion: {question}   (filter: {where})")
    for doc, meta, dist in zip(result["documents"][0], result["metadatas"][0], result["distances"][0]):
        print(f"  {dist:.3f}  [{meta['topic']}]  {doc}")


search("How much memory do the lab computers have?")
search("When do I have to hand in the first assignment?")
search("Do I have to come to every lab?")
search("How much memory do the lab computers have?", where={"topic": "deadlines"})
