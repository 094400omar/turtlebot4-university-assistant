"""Offline illustration of the review workflow using synthetic detector scores."""
import argparse
import math


def probability(raw):
    value = float(raw)
    if not math.isfinite(value) or not 0 <= value <= 1:
        raise ValueError("expected a probability between 0 and 1")
    return value


def review(score, threshold, decision=None):
    if score < threshold:
        return "Filtered by PC recheck", 0
    if decision == "confirm":
        return "Guard confirmed and assigned the case", 1
    if decision == "dismiss":
        return "Guard dismissed the case", 0
    return "Pending guard review", 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--score", required=True, type=probability)
    parser.add_argument("--threshold", required=True, type=probability)
    parser.add_argument("--decision", choices=("confirm", "dismiss"))
    args = parser.parse_args()
    state, warnings = review(args.score, args.threshold, args.decision)
    print(f"Case: {state}\nWarnings added: {warnings}")


if __name__ == "__main__":
    main()
