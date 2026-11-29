# Termin 08: Vektorske baze i RAG – paket sa kodom

Ovaj paket prati skriptu „Termin 08: Vektorske baze i RAG – praktični deo“.

## Sadržaj

- `resenje/`  – kompletan, radni projekat (kod, korpus `docs/`, test pitanja `eval_questions.json`).
- `starter/`  – isti projekat, ali sa funkcijama koje studenti sami pišu (ostavljene su kao `TODO` sa uputstvom):
  - `chunking.py` → `split_words` (Vežba 3)
  - `ingest.py` → poziv `collection.upsert(...)` (Vežba 3)
  - `ask.py` → `retrieve`, `build_prompt`, `answer` (Vežba 4)

Skripte `ingest.py` i `ask.py` imaju parametre komandne linije (`--chunk-words`, `--overlap`, `--reset`, `--k`, `--max-distance`, `--debug`...) koji se koriste u eksperimentima. `ingest.py` je običan skript bez funkcija, a `ask.py` zadržava funkcije `get_collection`, `retrieve`, `build_prompt`, `answer` i `show` jer ih koriste `evaluate.py` i `vezba4_retrieve.py`.

## Pokretanje (u folderu `resenje/` ili `starter/`)

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
ollama pull llama3.2:1b && ollama pull nomic-embed-text

python3 ingest.py            # faza 1: dokumenti -> baza (očekuje se 32 chunka)
python3 ask.py "Which port does the Airflow web interface use?"
python3 evaluate.py
```

Ostale skripte (`vezba1_*.py`, `vezba2_*.py`, `show_chunks.py`, `vezba4_retrieve.py`) opisane su u skripti, po vežbama.
