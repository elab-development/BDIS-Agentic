"""Vezba 4, korak 2: distance najblizeg chunka za relevantna i nerelevantna pitanja."""
from ask import get_collection, retrieve

questions = [
    ("relevant", "Which port does the Airflow web interface use?"),
    ("relevant", "How many points is the final integration project worth?"),
    ("relevant", "What happens to my files when the lab session ends?"),
    ("irrelevant", "What is the capital of Australia?"),
    ("irrelevant", "How do I bake a chocolate cake?"),
    ("irrelevant", "What is the Wi-Fi password in the lab?"),
]

collection = get_collection()
for kind, question in questions:
    best = retrieve(collection, question, k=1)[0]
    print(f"{best['distance']:.3f}  {kind:10}  {question}  ->  {best['source']}")
