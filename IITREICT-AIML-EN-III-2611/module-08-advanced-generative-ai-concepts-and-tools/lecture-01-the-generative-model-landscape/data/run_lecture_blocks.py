#!/usr/bin/env python3
"""Cumulative Colab namespace for lecture-01 Generative Model Landscape."""
from collections import Counter
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent

print("=== block1 load ===")
df = pd.read_csv(ROOT / "razorpay_merchant_ai_requests.csv")
print(df.shape[0], list(df.columns))

print("=== block2 kind counts ===")
kind = df["model_kind"].value_counts()
print(kind["generative"], kind["predictive_ml"])

print("=== block3 vendor among generative ===")
gen = df[df["model_kind"] == "generative"]
print(gen["vendor_tag"].value_counts().to_dict())

print("=== block4 modality access ===")
print(gen.groupby(["modality", "access_tier"]).size().to_dict())

print("=== block5 next token toy ===")
text = (ROOT / "merchant_faq_snippets.txt").read_text().lower()
tokens = text.replace("\n", " ").split()
follow = []
for i, t in enumerate(tokens[:-1]):
    if t == "settlement":
        follow.append(tokens[i + 1])
counts = Counter(follow)
print(dict(counts))

print("=== block6 exact count risk ===")
risk = df[(df["needs_exact_count"] == 1) & (df["model_kind"] == "generative")]
print(len(risk))

print("=== block7 analyst fit split ===")
print(
    int((df["analyst_fit"] == "strong_fit").sum()),
    int((df["analyst_fit"] == "caution").sum()),
    int((df["analyst_fit"] == "wrong_tool").sum()),
)

print("=== block8 predict only sklearn ===")
pred = df[df["model_kind"] == "predictive_ml"]
print(pred["vendor_tag"].unique().tolist(), len(pred))

print("=== closing ===")
print(98, 22, "usually", round(98 / 120, 2))