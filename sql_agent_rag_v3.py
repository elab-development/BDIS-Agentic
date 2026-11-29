# sql_agent_rag_v3.py - isto pitanje bez planiranja i sa planiranjem (planning_interval)
from openinference.instrumentation.smolagents import SmolagentsInstrumentor
from phoenix.otel import register
from smolagents import CodeAgent, PlanningStep

from tools.rag_tools import pretrazi_dokumenta, sql_upit
from utils.config import napravi_model

register()
SmolagentsInstrumentor().instrument()

model = napravi_model()

# Pitanje koje traži oba izvora: broj iz baze + pravilo iz dokumenta
pitanje = ("Koliko je ukupno napojnica (kolona tip) u bazi i koliki deo od toga, "
           "po pravilniku restorana, pripada kuhinji?")

# Poziva se čim agent napravi plan (PlanningStep)
def interrupt_after_plan(memory_step, agent):
    print("\nPREDLOŽENI PLAN:")
    print(memory_step.plan)
    odgovor = input("Odobravaš li plan? (d/n): ")
    if odgovor.lower() == "n":
        agent.interrupt()   # agent staje pre sledećeg koraka

def pokreni(interval):
    # interval=None: bez planiranja; interval=2: plan pre prvog koraka
    # i zatim ponovo na svaka 2 koraka
    agent = CodeAgent(
        tools=[sql_upit, pretrazi_dokumenta],
        model=model,
        max_steps=6,
        planning_interval=interval,
        step_callbacks={PlanningStep: interrupt_after_plan},
        instructions="Odgovaraj na srpskom jeziku. Iznose navedi sa dve decimale.",
    )
    # Svi prethodni koraci u memoriji su sacuvani
    # agent.run(pitanje, reset=False)
    # agent.run(pitanje, reset=False)
    try:
        agent.run(pitanje, reset=False)
    except Exception as greska:  # noqa: BLE001
        print("Izvršavanje prekinuto:", greska)

# print("=== BEZ PLANIRANJA ===")
# pokreni(None)
print("\n=== SA PLANIRANJEM (planning_interval=3) ===")
pokreni(3)