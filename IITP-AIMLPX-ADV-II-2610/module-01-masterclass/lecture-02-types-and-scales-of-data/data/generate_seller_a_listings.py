"""Generate Seller A's listing sheet (120 rows, seed 2614) for Types and Scales of Data.

Run: python3 generate_seller_a_listings.py   (writes seller_a_listings.csv next to this file)
All rows are invented for teaching.
"""
import csv
import random
from pathlib import Path

random.seed(2614)

CATEGORY_COUNTS = {"kurta": 30, "top": 24, "dupatta": 20, "jeans": 18, "shoes": 15, "bag": 13}
PRICE_LADDER = {
    "kurta": [399, 449, 499, 549, 599, 649, 699, 799, 899],
    "top": [299, 349, 399, 449, 499, 549, 599],
    "dupatta": [199, 249, 299, 349, 399, 449],
    "jeans": [699, 799, 899, 999, 1099, 1199, 1299],
    "shoes": [599, 699, 799, 899, 999, 1199, 1399],
    "bag": [499, 599, 699, 799, 999, 1199, 1499],
}
COLOURS = ["red", "blue", "green", "black", "white", "yellow", "pink", "maroon"]
PINCODES = [110001, 380001, 400001, 411001, 500001, 560001, 600001, 700001]
GRADE_WEIGHTS = [("A", 0.35), ("B", 0.45), ("C", 0.20)]
RATING_WEIGHTS = [(1, 0.05), (2, 0.08), (3, 0.17), (4, 0.40), (5, 0.30)]
YEARS = [2022, 2023, 2024, 2025, 2026]

NOTE_A = [
    "fabric feels slightly thick", "stitching checked twice", "colour looks darker in photos",
    "packaging was replaced", "label printed in two languages", "photo shot in morning light",
    "buyers ask about washing", "size chart pasted in photo", "lining added last month",
    "zip tested on sample", "price matched with last season", "tag placed at the back",
]
NOTE_B = [
    "restock before Friday", "move to front shelf", "check once more on Monday",
    "pack with tissue paper", "keep away from the window", "hold two pieces for festival",
    "photograph again next week", "remove if no sale in a month", "ask supplier for more",
    "bundle with matching dupatta", "list in the weekend offer", "recheck count at month end",
]


def weighted(options):
    r = random.random()
    acc = 0.0
    for value, w in options:
        acc += w
        if r <= acc:
            return value
    return options[-1][0]


def build():
    cats = []
    for c, n in CATEGORY_COUNTS.items():
        cats += [c] * n
    random.shuffle(cats)
    zero_rows = set(random.sample(range(120), 9))
    notes_seen = set()
    rows = []
    for i, cat in enumerate(cats, start=1):
        while True:
            note = f"{random.choice(NOTE_A)}, {random.choice(NOTE_B)}"
            if note not in notes_seen or random.random() < 0.04:
                break
        notes_seen.add(note)
        rows.append({
            "listing_id": f"LST-{i:03d}",
            "category": cat,
            "colour": random.choice(COLOURS),
            "quality_grade": weighted(GRADE_WEIGHTS),
            "star_rating": weighted(RATING_WEIGHTS),
            "storage_temp_c": random.randint(14, 32),
            "listed_year": random.choice(YEARS),
            "price_rupees": random.choice(PRICE_LADDER[cat]),
            "stock_units": 0 if (i - 1) in zero_rows else random.randint(3, 120),
            "warehouse_pincode": random.choice(PINCODES),
            "seller_note": note,
        })
    return rows


if __name__ == "__main__":
    rows = build()
    out = Path(__file__).parent / "seller_a_listings.csv"
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print("wrote", out, len(rows))
