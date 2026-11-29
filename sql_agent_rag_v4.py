# sql_agent_rag_v5.py - isti agent (SQL + dokumenta), ali sa web interfejsom (GradioUI)
from smolagents import CodeAgent, GradioUI

from tools.rag_tools import pretrazi_dokumenta, sql_upit
from utils.config import napravi_model

agent = CodeAgent(
    tools=[sql_upit, pretrazi_dokumenta],
    model=napravi_model(),
    max_steps=6,
    instructions="Odgovaraj na srpskom jeziku. Iznose navedi sa dve decimale.",
)

# share=False: samo lokalno (podrazumevano bi se napravio javni link)
GradioUI(agent).launch(share=False)