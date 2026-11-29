# Alat: pretraga po značenju
import json
import os
import sqlite3

from smolagents import tool

from utils.embed import daj_vektor
from utils.izracunaj_kosinus import kosinus

# 1. Učitavamo indeks koji je napravio indeksiraj.py
if not os.path.exists("indeks.json"):
    raise SystemExit("Nema indeks.json. Prvo pokreni: python indeksiraj.py")
with open("indeks.json", encoding="utf-8") as f:
    indeks = json.load(f)
print("Učitano dokumenata:", len(indeks))

@tool
def pretrazi_dokumenta(upit: str) -> str:
    """Pretražuje dokumenta restorana po značenju: meni, alergene, pravilnik o
    napojnicama, radno vreme, otkazivanje rezervacija i recenzije gostiju.

    Args:
        upit: Šta se traži, opisano običnom rečenicom, na primer "kako se dele napojnice".
    """
    vektor_upita = daj_vektor(upit)
    ocene = []
    for dok in indeks:
        ocena = kosinus(vektor_upita, dok["vektor"])
        ocene.append((ocena, dok["naziv"], dok["tekst"]))
    ocene.sort(reverse=True)  # najveća sličnost prva
    rezultat = ""
    for ocena, naziv, tekst in ocene[:2]:
        rezultat = rezultat + "[" + naziv + "] sličnost: " + str(round(ocena, 2)) + "\n"
        rezultat = rezultat + tekst + "\n\n"
    return rezultat

if not os.path.exists("restoran.db"):
    raise SystemExit("Nema restoran.db. Prvo pokreni: python -m utils.baza")


@tool
def sql_upit(upit: str) -> str:
    """Izvršava SQL upit nad bazom restorana (samo čitanje) i vraća redove kao tekst.
    Baza ima dve tabele povezane kolonom receipt_id:
    receipts (receipt_id INTEGER, customer_name TEXT, price REAL, tip REAL)
    waiters (receipt_id INTEGER, waiter_name TEXT)

    Args:
        upit: SQL upit koji treba izvršiti (SQLite sintaksa).
    """
    # mode=ro = baza se otvara samo za čitanje, agent ne može da je izmeni
    veza = sqlite3.connect("file:restoran.db?mode=ro", uri=True)
    try:
        return str(veza.execute(upit).fetchall())
    except Exception as greska:  # noqa: BLE001
        return "Greška u upitu: " + str(greska)
    finally:
        veza.close()