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
    # TODO (Vezba 3, korak 2):
    #   1. podeli tekst na reci: text.split()
    #   2. ako reci ima max_words ili manje, vrati [text]
    #   3. inace pomeraj prozor od max_words reci za korak max_words - overlap
    #      i svaki prozor spoji nazad u tekst (" ".join(...))
    #   4. zavrsi petlju kada prozor dosegne kraj teksta
    raise NotImplementedError("split_words nije implementirana")


def chunk_document(text, max_words, overlap):
    """Dokument -> lista chunkova. Naslov sekcije se dodaje na pocetak teksta chunka."""
    chunks = []
    for title, body in split_sections(text):
        for piece in split_words(body, max_words, overlap):
            chunks.append({"section": title, "text": f"{title}\n{piece}"})
    return chunks
