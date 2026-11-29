# indeksiraj.py - za svaki dokument čuva tekst i njegov vektor u indeks.json
import json
import os

from utils.embed import daj_vektor

indeks = []
for ime in sorted(os.listdir("docs")):
    with open("docs/" + ime, encoding="utf-8") as f:
        tekst = f.read()
    vektor = daj_vektor(tekst)
    indeks.append({"naziv": ime, "tekst": tekst, "vektor": vektor})
    print("Indeksiran:", ime, "| dimenzija vektora:", len(vektor))

with open("indeks.json", "w", encoding="utf-8") as f:
    json.dump(indeks, f)
print("Sačuvano u indeks.json")