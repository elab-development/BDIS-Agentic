# ask.py - Faza 2 RAG-a: pitanje -> pretraga -> prompt -> odgovor sa izvorima
import argparse
import chromadb
from config import COLLECTION, DB_DIR, MAX_DISTANCE, TOP_K
from ollama_client import chat, embed_query

NO_ANSWER = "I could not find this in the provided documents."
# Sistemski prompt: pravila ponasanja modela
SYSTEM_PROMPT = ("You are a careful assistant that answers questions about the user's documents. " +
                 "Use ONLY the information in the CONTEXT section of the message. " +
                 'If the context does not contain the answer, reply exactly: "' + NO_ANSWER + '" ' +
                 "Keep the answer short: one to three sentences. " +
                 "End with the names of the source files in square brackets, for example [grading_policy.md].")

def get_collection(db_dir=DB_DIR):
    # Otvara postojecu bazu koju je napravio ingest.py
    return chromadb.PersistentClient(path=db_dir).get_collection(COLLECTION)

def retrieve(collection, question, k=TOP_K):
    # Pretraga: vraca k najblizih chunkova (manja distanca = blizi chunk)
    # TODO (Vezba 4, korak 1):
    #   1. embedding pitanja: embed_query(question)
    #   2. result = collection.query(query_embeddings=[...], n_results=k)
    #   3. za svaki rezultat napravi recnik sa kljucevima
    #      "text", "source", "section", "distance" (rezultati su u result[...][0])
    raise NotImplementedError("retrieve nije implementirana")

def build_prompt(question, hits):
    # Poruka za model: svaki chunk sa nazivom izvora, pa pitanje
    # TODO (Vezba 4, korak 1): vrati tekst oblika
    #   CONTEXT:
    #   [source]
    #   text ...        (chunkovi razdvojeni praznim redom)
    #
    #   QUESTION: <pitanje>
    raise NotImplementedError("build_prompt nije implementirana")

def answer(collection, question, k=TOP_K, max_distance=MAX_DISTANCE):
    # TODO (Vezba 4, korak 1):
    #   1. hits = retrieve(...)
    #   2. used = chunkovi sa distance <= max_distance
    #   3. ako used nema elemenata: vrati recnik sa answer=NO_ANSWER i bez poziva modela
    #   4. inace pozovi chat(SYSTEM_PROMPT, build_prompt(question, used))
    #   Povratna vrednost: recnik sa kljucevima "answer", "retrieved", "used", "prompt_tokens"
    raise NotImplementedError("answer nije implementirana")

def show(question, result, debug=False):
    print("\nQ: " + question)
    print("A: " + result["answer"])
    print("Retrieved chunks (distance, source, section):")
    for h in result["retrieved"]:
        mark = "used" if h in result["used"] else "below threshold"
        print("  " + format(h["distance"], ".3f") + "  " + h["source"] + "  [" + h["section"] + "]  (" + mark + ")")
        if debug:
            print("      " + h["text"].replace("\n", "\n      "))
    if debug and result["prompt_tokens"] is not None:
        print("Prompt tokens sent to the model: " + str(result["prompt_tokens"]))


# Pokretanje iz terminala (ne izvrsava se kada evaluate.py uveze ask.py)
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("question", nargs="?")  # ako se izostavi, program pita u petlji
    parser.add_argument("--db", default=DB_DIR)
    parser.add_argument("--k", type=int, default=TOP_K)
    parser.add_argument("--max-distance", type=float, default=MAX_DISTANCE)
    parser.add_argument("--debug", action="store_true")
    args = parser.parse_args()
    collection = get_collection(args.db)
    if args.question:
        show(args.question, answer(collection, args.question, args.k, args.max_distance), args.debug)
    else:
        while True:
            question = input("\nQuestion (empty line to quit): ").strip()
            if question == "":
                break
            show(question, answer(collection, question, args.k, args.max_distance), args.debug)
