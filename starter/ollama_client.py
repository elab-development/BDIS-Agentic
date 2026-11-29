"""Tanak sloj iznad Ollama REST API-ja: embeddings i generisanje odgovora."""
import requests

from config import EMBED_MODEL, LLM_MODEL, NUM_CTX, OLLAMA_URL


def embed(texts):
    """Vraca listu embedding vektora, po jedan za svaki tekst."""
    response = requests.post(
        f"{OLLAMA_URL}/api/embed",
        json={"model": EMBED_MODEL, "input": texts},
        timeout=120,
    )
    response.raise_for_status()
    return response.json()["embeddings"]


def embed_documents(texts):
    """Embedding za dokumente koji se cuvaju u bazi (nomic zahteva prefiks)."""
    return embed(["search_document: " + t for t in texts])


def embed_query(text):
    """Embedding za korisnikovo pitanje (drugi prefiks nego za dokumente)."""
    return embed(["search_query: " + text])[0]


def chat(system_prompt, user_prompt):
    """Salje sistemski prompt i upit modelu. Vraca (odgovor, tokeni upita, tokeni odgovora)."""
    response = requests.post(
        f"{OLLAMA_URL}/api/chat",
        json={
            "model": LLM_MODEL,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "stream": False,
            "options": {"temperature": 0, "num_ctx": NUM_CTX},
        },
        timeout=600,
    )
    response.raise_for_status()
    data = response.json()
    return data["message"]["content"], data.get("prompt_eval_count"), data.get("eval_count")
