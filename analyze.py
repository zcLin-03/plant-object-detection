"""Compare the two detector ablations."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read_rows(filename):
    with (ROOT / filename).open(encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))


def drop_points(dataset):
    scores = {r["variant"]: float(r["map50"]) for r in read_rows("detection.csv")
              if r["dataset"] == dataset}
    return {name: round(100 * (scores["full"] - score), 1)
            for name, score in scores.items() if name.startswith("without ")}


if __name__ == "__main__":
    for dataset in ("MTDC", "DRPD"):
        print(dataset, "mAP50 drops in points:", drop_points(dataset))
