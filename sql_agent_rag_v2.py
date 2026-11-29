# v7_rag_agent.py - agent koji pretražuje dokumenta po značenju (embeddings)
from smolagents import CodeAgent

from tools.rag_tools import pretrazi_dokumenta
from utils.config import napravi_model

# Agent (isti kao u V6, samo je alat drugačiji)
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
    "Koliko pre dolaska mogu da otkažem rezervaciju?",
]
for pitanje in pitanja:
    print("\nPITANJE:", pitanje)
    print("ODGOVOR:", agent.run(pitanje))