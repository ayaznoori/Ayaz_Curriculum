"""Generate blinkit_sla_orders.csv (120 rows, seed 26114) for lecture-06."""

import random
from pathlib import Path

import pandas as pd

SEED = 26114
SLA_MIN = 18
STORES = ["DS-Indiranagar", "DS-Koramangala", "DS-HSR", "DS-Whitefield"]
CATEGORIES = ["Grocery", "Snacks", "Dairy", "Personal"]

rng = random.Random(SEED)
rows = []
for i in range(120):
    store = rng.choice(STORES)
    hour = rng.choices(
        list(range(8, 23)),
        weights=[1, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 9, 8, 6],
        k=1,
    )[0]
    category = rng.choice(CATEGORIES)
    rain = rng.random() < 0.24
    base = rng.gauss(13.5, 3.8)
    if rain:
        base += rng.uniform(2.5, 9)
    if store == "DS-Whitefield":
        base += rng.uniform(1, 4)
    if category == "Dairy":
        base += rng.uniform(0.5, 3)
    if hour >= 19:
        base += rng.uniform(1, 5)
    delivery = max(6, min(50, round(base, 1)))
    met = "yes" if delivery <= SLA_MIN else "no"
    rows.append(
        {
            "order_id": f"BL{i + 1:04d}",
            "store": store,
            "order_hour": hour,
            "category": category,
            "delivery_min": delivery,
            "sla_min": SLA_MIN,
            "met_sla": met,
            "rain": int(rain),
            "order_value_inr": rng.randint(149, 2199),
        }
    )

rows[7]["order_value_inr"] = "1,299"
rows[52]["delivery_min"] = 52.0
rows[52]["met_sla"] = "no"

df = pd.DataFrame(rows)
out = Path(__file__).resolve().parent / "blinkit_sla_orders.csv"
df.to_csv(out, index=False)
print(f"wrote {out} shape={df.shape}")