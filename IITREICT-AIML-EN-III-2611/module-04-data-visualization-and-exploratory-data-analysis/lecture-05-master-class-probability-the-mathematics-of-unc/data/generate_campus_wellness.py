"""Generate campus_wellness_screenings.csv (120 rows, seed fixed)."""
import csv
import random
from pathlib import Path

SEED = 2611
N = 120
OUT = Path(__file__).resolve().parent / "campus_wellness_screenings.csv"

random.seed(SEED)

rows = []
for i in range(1, N + 1):
    rows.append(
        {
            "screening_id": f"SCR-{i:03d}",
            "has_fever": 0,
            "has_cough": 0,
            "has_rare_condition": 0,
            "rapid_test_positive": 0,
        }
    )

# Rare condition: 1 of 120 (~0.83%; Topic 4 uses the 1% textbook rates).
rows[7]["has_rare_condition"] = 1

# Fever / cough with planned overlap for P(A or B).
fever_ids = {3, 5, 8, 11, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40}
cough_ids = {5, 8, 12, 15, 18, 21, 24, 27, 30, 33, 36, 39, 42, 45, 48, 51, 54, 57}
both = fever_ids & cough_ids
for idx in fever_ids:
    rows[idx - 1]["has_fever"] = 1
for idx in cough_ids:
    rows[idx - 1]["has_cough"] = 1

# Rapid test: 90% sens for sick, 10% false positive for healthy (90% specific).
rows[7]["rapid_test_positive"] = 1
healthy = [r for r in rows if not r["has_rare_condition"]]
random.shuffle(healthy)
for r in healthy[:12]:
    r["rapid_test_positive"] = 1

with OUT.open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(
        f,
        fieldnames=[
            "screening_id",
            "has_fever",
            "has_cough",
            "has_rare_condition",
            "rapid_test_positive",
        ],
    )
    w.writeheader()
    w.writerows(rows)

print("wrote", OUT, "rows", len(rows))