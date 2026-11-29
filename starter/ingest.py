# ingest.py - Faza 1 RAG-a: dokumenti -> chunkovi -> embeddings -> vektorska baza
import argparse
import hashlib
import pathlib
import chromadb
from chunking import chunk_document
from config import CHUNK_OVERLAP, CHUNK_WORDS, COLLECTION, DB_DIR, DOCS_DIR
from ollama_client import embed_documents

# Argumenti komandne linije; ako se ne navedu, koriste se vrednosti iz config.py
parser = argparse.ArgumentParser()
parser.add_argument("--docs", default=DOCS_DIR)
parser.add_argument("--db", default=DB_DIR)
parser.add_argument("--chunk-words", type=int, default=CHUNK_WORDS)
parser.add_argument("--overlap", type=int, default=CHUNK_OVERLAP)
parser.add_argument("--reset", action="store_true")  # prvo obrisi celu kolekciju
args = parser.parse_args()

# Otvaramo bazu; sa --reset prvo brisemo staru kolekciju
client = chromadb.PersistentClient(path=args.db)
if args.reset:
    try:
        client.delete_collection(COLLECTION)
    except Exception:
        pass  # kolekcija ne postoji, nema sta da se brise
collection = client.get_or_create_collection(COLLECTION, metadata={"hnsw:space": "cosine"})

files = sorted(pathlib.Path(args.docs).glob("*.md"))

for path in files:
    text = path.read_text(encoding="utf-8")

    # Otisak zavisi od teksta i od parametara deljenja
    fingerprint = hashlib.sha256((text + "|" + str(args.chunk_words) + "|" + str(args.overlap)).encode()).hexdigest()

    # Ako je fajl vec u bazi sa istim otiskom, nista se nije promenilo
    old = collection.get(where={"source": path.name}, limit=1)
    if len(old["ids"]) > 0 and old["metadatas"][0]["fingerprint"] == fingerprint:
        print("  skip    " + path.name + " (unchanged)")
        continue

    # Brisemo staru verziju fajla (nova verzija moze imati manje chunkova)
    collection.delete(where={"source": path.name})

    # Delimo dokument na chunkove i pripremamo liste za upis
    chunks = chunk_document(text, args.chunk_words, args.overlap)
    ids = []
    texts = []
    metadatas = []
    for i in range(len(chunks)):
        ids.append(path.name + "::" + str(i))  # npr. faq.md::0
        texts.append(chunks[i]["text"])
        metadatas.append({"source": path.name, "chunk": i, "section": chunks[i]["section"], "fingerprint": fingerprint})

    # Embeddings: Ollami saljemo po 16 tekstova odjednom
    vectors = []
    for start in range(0, len(texts), 16):
        vectors = vectors + embed_documents(texts[start:start + 16])

    # TODO (Vezba 3, korak 4): upisi chunkove u kolekciju pomocu collection.upsert(...)
    #   ids        -> lista ids
    #   documents  -> lista texts
    #   embeddings -> lista vectors
    #   metadatas  -> lista metadatas
    raise NotImplementedError("upsert nije implementiran")
    print("  ingest  " + path.name + ": " + str(len(chunks)) + " chunks")

# Brisemo iz baze fajlove kojih vise nema u folderu
names_in_folder = []
for path in files:
    names_in_folder.append(path.name)
names_in_db = []
for meta in collection.get()["metadatas"]:
    if meta["source"] not in names_in_db:
        names_in_db.append(meta["source"])
for name in sorted(names_in_db):
    if name not in names_in_folder:
        collection.delete(where={"source": name})
        print("  removed " + name + " (file no longer exists)")

print("Total chunks in collection: " + str(collection.count()))
