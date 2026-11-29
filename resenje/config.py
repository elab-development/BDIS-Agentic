"""Zajednicka podesavanja za ceo projekat."""

OLLAMA_URL = "http://localhost:11434"
EMBED_MODEL = "nomic-embed-text"
LLM_MODEL = "llama3.2:1b"

DOCS_DIR = "docs"
DB_DIR = "chroma_db"
COLLECTION = "knowledge"

CHUNK_WORDS = 150      # najveci broj reci u jednom chunku
CHUNK_OVERLAP = 30     # broj reci koje se ponavljaju izmedju susednih chunkova
TOP_K = 3              # koliko se najblizih chunkova preuzima iz baze
MAX_DISTANCE = 0.6     # chunkovi dalji od ovoga se ne salju modelu (kalibrise se u Vezbi 4)
NUM_CTX = 4096         # velicina kontekstnog prozora koja se trazi od Ollame
