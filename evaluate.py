import csv
from pathlib import Path
from search import Search


def evaluate(filename="queries.csv"):
    engine = Search()
    counts = {"known": [0, 0], "unknown": [0, 0]}
    with Path(__file__).with_name(filename).open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            result, score = engine.find(row["query"])
            pred = result["id"] if result else "unknown"
            expected = row["expected"]
            group = "unknown" if expected == "unknown" else "known"
            counts[group][1] += 1
            counts[group][0] += int(pred == expected)
            if pred != expected:
                print(f"{row['query']} | {expected} -> {pred} ({score:.2f})")
    for group, (correct, total) in counts.items():
        print(f"{group}: {correct}/{total} ({correct / total:.1%})")


if __name__ == "__main__":
    evaluate()
    print("Additional examples:")
    evaluate("extra.csv")
