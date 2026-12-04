"""Generate policy_help_docs.csv (120 rows, seed 42)."""
from __future__ import annotations

import random

import pandas as pd

from toy_embedder import embed_text

random.seed(42)

LANES = ["health", "motor", "travel", "life"]
TITLES = {
    "health": [
        "Cashless hospital list for {city}",
        "Claim documents for day-care procedure",
        "Pre-auth delay on planned surgery",
        "Nominee name mismatch on health card",
        "Room rent cap in metro hospitals",
    ],
    "motor": [
        "Garage estimate above IDV limit",
        "Zero dep add-on after minor accident",
        "Renew motor policy without inspection",
        "Third party claim from highway incident",
        "NCB transfer to new vehicle",
    ],
    "travel": [
        "Flight cancel refund timeline",
        "Baggage delay claim abroad",
        "Schengen visa cover letter wording",
        "Trip cancel due to hospital admission",
        "Domestic travel extension mid-trip",
    ],
    "life": [
        "Term plan nominee KYC pending",
        "Premium due grace period rules",
        "Maturity payout to joint holder",
        "Rider claim on critical illness",
        "Address change before renewal",
    ],
}
BODIES = [
        "Upload PAN and Aadhaar when nominee spelling differs by one character.",
        "Premium reminders go out seven days before the due date on SMS.",
        "Cashless works only when the hospital is on the approved network list.",
        "Garage photos and FIR copy are needed when damage crosses the deductible.",
        "Travel cancel claims need boarding pass and doctor certificate together.",
        "KYC refresh is mandatory before any claim above fifty thousand rupees.",
        "Motor renew without inspection applies only when no claim was reported.",
        "Flight refund follows airline rules; insurer covers only listed trip hazards.",
    ]


def main() -> None:
    rows = []
    for i in range(1, 121):
        lane = LANES[(i - 1) % 4]
        if i == 119:
            lane = "health"
        title_tpl = TITLES[lane][(i - 1) % len(TITLES[lane])]
        city = ["Pune", "Jaipur", "Kochi", "Indore"][(i - 1) % 4]
        title = title_tpl.format(city=city)
        body = BODIES[(i - 1) % len(BODIES)]
        if i in {7, 44, 88}:
            body = ""
        if i == 60:
            title = title.upper() + "   "
        text = f"{title} {body}"
        vec = embed_text(text)
        row = {
            "doc_id": f"H{i:04d}",
            "product_lane": lane,
            "title": title.strip() if i != 60 else title,
            "body_text": body,
        }
        for d in range(6):
            row[f"emb_{d}"] = round(float(vec[d]), 6)
        rows.append(row)
    df = pd.DataFrame(rows)
    df.to_csv("policy_help_docs.csv", index=False)
    print(len(df), df["product_lane"].value_counts().to_dict())


if __name__ == "__main__":
    main()