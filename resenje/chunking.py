"""Deljenje dokumenata na chunkove."""
import re


def split_sections(text):
    """Deli markdown dokument na sekcije po naslovima. Vraca listu (naslov, telo)."""
    sections = []
    title = "Introduction"
    body = []
    for line in text.splitlines():
        if re.match(r"^#{1,3}\s", line):
            if "".join(body).strip():
                sections.append((title, "\n".join(body).strip()))
            title = line.lstrip("#").strip()
            body = []
        else:
            body.append(line)
    if "".join(body).strip():
        sections.append((title, "\n".join(body).strip()))
    return sections


def split_words(text, max_words, overlap):
    """Deli tekst na delove od najvise max_words reci; susedni delovi dele overlap reci."""
    words = text.split()
    if len(words) <= max_words:
        return [text]
    step = max_words - overlap
    pieces = []
    for start in range(0, len(words), step):
        pieces.append(" ".join(words[start:start + max_words]))
        if start + max_words >= len(words):
            break
    return pieces


def chunk_document(text, max_words, overlap):
    """Dokument -> lista chunkova. Naslov sekcije se dodaje na pocetak teksta chunka."""
    chunks = []
    for title, body in split_sections(text):
        for piece in split_words(body, max_words, overlap):
            chunks.append({"section": title, "text": f"{title}\n{piece}"})
    return chunks
