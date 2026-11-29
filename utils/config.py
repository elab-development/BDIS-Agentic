# config.py - jedno mesto gde pravimo model (koriste ga sve ostale skripte)
import os

from dotenv import load_dotenv
from openai import OpenAI
from smolagents import OpenAIModel

load_dotenv()  # čita promenljive iz .env fajla

def napravi_model():
    kljuc = os.getenv("GEMINI_API_KEY")
    if not kljuc:
        raise SystemExit("Nedostaje GEMINI_API_KEY u .env fajlu.")
    # Gemini ima OpenAI-kompatibilan API, pa koristimo OpenAIModel
    # iz smolagents biblioteke
    return OpenAIModel(
        model_id=os.getenv("GEMINI_MODEL", "gemini-3.8-flash"),
        api_base="https://generativelanguage.googleapis.com/v1beta/openai/",
        api_key=kljuc,
    )
load_dotenv()
def napravi_embed_klijenta():
    # običan OpenAI klijent: OpenAIModel iz smolagents služi samo za chat
    return OpenAI(
        api_key=os.getenv("GEMINI_API_KEY"),
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    )



# Brza provera ključa i veze: python config.py
if __name__ == "__main__":
    model = napravi_model()
    poruke = [{"role": "user", "content": [{"type": "text", "text": "Reci samo: radi"}]}]
    odgovor = model(poruke)
    print("Odgovor modela:", odgovor.content)