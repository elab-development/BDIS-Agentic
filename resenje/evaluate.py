"""Evaluacija: da li pretraga pronalazi pravi dokument i da li odbija pitanja bez odgovora."""
import argparse
import json

from ask import answer, get_collection, retrieve
from config import DB_DIR, MAX_DISTANCE, TOP_K


def main():
    parser = argparse.ArgumentParser(description="Evaluate retrieval on a set of test questions.")
    parser.add_argument("--db", default=DB_DIR)
    parser.add_argument("--questions", default="eval_questions.json")
    parser.add_argument("--k", type=int, default=TOP_K)
    parser.add_argument("--max-distance", type=float, default=MAX_DISTANCE)
    parser.add_argument("--answers", action="store_true", help="also generate answers (slow on CPU)")
    args = parser.parse_args()

    with open(args.questions, encoding="utf-8") as f:
        questions = json.load(f)
    collection = get_collection(args.db)

    in_top_k = top_1 = positives = rejected = negatives = keyword_ok = 0
    print(f"k={args.k}  max_distance={args.max_distance}\n")
    for item in questions:
        hits = retrieve(collection, item["question"], args.k)
        sources = [h["source"] for h in hits]
        best = hits[0]["distance"]

        if item["expected_source"] is None:
            negatives += 1
            ok = best > args.max_distance
            rejected += ok
            verdict = "OK  rejected" if ok else "FAIL not rejected"
        else:
            positives += 1
            found = item["expected_source"] in sources
            first = sources[0] == item["expected_source"]
            in_top_k += found
            top_1 += first
            verdict = "OK  top-1" if first else ("OK  in top-k" if found else "FAIL not found")

        print(f"{verdict:18} {best:.3f}  {item['question'][:55]}")
        if args.answers and item["expected_source"] is not None:
            text = answer(collection, item["question"], args.k, args.max_distance)["answer"]
            has_keyword = item["expected_keyword"].lower() in text.lower()
            keyword_ok += has_keyword
            print(f"{'':18} answer {'contains' if has_keyword else 'MISSES'} '{item['expected_keyword']}': {text[:90]!r}")

    print(f"\nRetrieval, expected file in top-{args.k}: {in_top_k}/{positives}")
    print(f"Retrieval, expected file ranked first:  {top_1}/{positives}")
    print(f"Questions without an answer rejected:   {rejected}/{negatives}")
    if args.answers:
        print(f"Answers containing the expected fact:   {keyword_ok}/{positives}")


if __name__ == "__main__":
    main()
