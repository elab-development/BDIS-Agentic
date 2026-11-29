# v6_dokumenta.py - agent koji pretražuje dokumenta restorana (pretraga po ključnim rečima)
import os
import re
import sqlite3

from smolagents import CodeAgent, tool

from utils.config import napravi_model

# 1. Indeks u memoriji: svaki fajl iz foldera dokumenta/ postaje jedan red
# check_same_thread=False jer agent izvršava alat u drugoj niti
veza = sqlite3.connect(":memory:", check_same_thread=False)
veza.execute("CREATE VIRTUAL TABLE dokumenta USING fts5(naziv, tekst)")
for ime in sorted(os.listdir("dokumenta")):
    with open("dokumenta/" + ime, encoding="utf-8") as f:
        veza.execute("INSERT INTO dokumenta VALUES (?, ?)", (ime, f.read()))
veza.commit()
broj = veza.execute("SELECT COUNT(*) FROM dokumenta").fetchone()[0]
print("Indeksirano dokumenata:", broj)


# 2. Alat: pretraga dokumenata
@tool
def pretrazi_dokumenta(upit: str) -> str:
    """Pretražuje dokumenta restorana: meni, alergene, pravilnik o napojnicama,
    radno vreme, otkazivanje rezervacija i recenzije gostiju.
    Traži cele reči iz upita, pa koristi ključne reči, a ne cele rečenice.

    Args:
        upit: Ključne reči za pretragu, na primer "pravilnik napojnice".
    """
    # uzimamo samo reči i spajamo ih sa OR (dovoljno je da se pojavi jedna)
    reci = re.findall(r"\w+", upit)
    if not reci:
        return "Prazan upit."
    izraz = " OR ".join('"' + r + '"' for r in reci)
    sql = ("SELECT naziv, tekst FROM dokumenta WHERE dokumenta MATCH ? "
           "ORDER BY bm25(dokumenta) LIMIT 3")
    redovi = veza.execute(sql, (izraz,)).fetchall()
    if len(redovi) == 0:
        return "Nema rezultata za: " + upit + ". Probaj druge ključne reči."
    rezultat = ""
    for naziv, tekst in redovi:
        rezultat = rezultat + "[" + naziv + "]\n" + tekst + "\n\n"
    return rezultat


# 3. Agent sa jednim alatom
agent = CodeAgent(
    tools=[pretrazi_dokumenta],
    model=napravi_model(),
    max_steps=6,
    instructions="Odgovaraj na srpskom jeziku. Za pitanja o pravilima restorana koristi pretragu dokumenata.",
)

pitanja = [
    "Kako se dele napojnice u restoranu?",
    "Koja jela sadrže orahe?",
    "Do kog sata restoran radi petkom?",
]
for pitanje in pitanja:
    print("\nPITANJE:", pitanje)
    print("ODGOVOR:", agent.run(pitanje))