import os

from utils.config import napravi_embed_klijenta

MODEL = os.getenv("GEMINI_EMBED_MODEL", "gemini-embedding-001")
klijent = napravi_embed_klijenta()

def daj_vektor(tekst):
    """Vraća listu brojeva (vektor) koja predstavlja značenje teksta.
    Encoding format predstavlja oblik u kome API vraca emmbedinge u ovom slucaju lista float brojeva"""
    odgovor = napravi_embed_klijenta().embeddings.create(model=MODEL, input=tekst, encoding_format="float")
    return odgovor.data[0].embedding