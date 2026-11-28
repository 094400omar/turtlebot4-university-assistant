"""Compare two reported validation runs. Uses only the Python standard library."""
import argparse
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "results" / "training-runs.csv"


def main():
    with DATA.open(newline="", encoding="utf-8") as source:
        runs = {int(row["run"]): row for row in csv.DictReader(source)}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", type=int, choices=runs, default=2)
    parser.add_argument("--candidate", type=int, choices=runs, default=4)
    args = parser.parse_args()
    before, after = runs[args.baseline], runs[args.candidate]
    print(f'{before["description"]} -> {after["description"]}')
    for metric in ("precision", "recall", "map50", "best_f1"):
        delta = 100 * (float(after[metric]) - float(before[metric]))
        print(f"{metric}: {before[metric]} -> {after[metric]} ({delta:+.1f} percentage points)")
    for metric in ("missed_cigarettes", "missed_vapes", "background_false_positives"):
        delta = int(after[metric]) - int(before[metric])
        print(f"{metric}: {before[metric]} -> {after[metric]} ({delta:+d})")


if __name__ == "__main__":
    main()
