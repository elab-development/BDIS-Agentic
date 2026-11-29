"""Vezba 2, korak 5: baza je trajna - ova skripta ne upisuje nista, samo cita."""
import chromadb

collection = chromadb.PersistentClient(path="chroma_demo").get_collection("demo")
print("items found after restart:", collection.count())
