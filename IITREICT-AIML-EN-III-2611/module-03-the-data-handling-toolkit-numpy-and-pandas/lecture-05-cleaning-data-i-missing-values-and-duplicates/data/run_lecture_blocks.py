#!/usr/bin/env python3
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

import pandas as pd

df = pd.read_csv("data/hostel_room_scores.csv")

print("=== T1 detect ===")
print(int(df.isna().sum().sum()))
print(int(df["clean_score"].isna().sum()))
print(int(df["inspected"].isna().sum()))

print("=== T2 median fill score ===")
score = pd.to_numeric(df["clean_score"], errors="coerce")
med = score.median()
filled = score.fillna(med)
print(round(float(med), 1))
print(int(filled.isna().sum()))

print("=== T2 drop missing inspected ===")
work = df.copy()
work["clean_score"] = filled
trim = work.dropna(subset=["inspected"])
print(int(trim.shape[0]))

print("=== T3 duplicates ===")
print(int(df.duplicated().sum()))
deduped = df.drop_duplicates()
print(int(deduped.shape[0]))

print("=== T4 north mean ===")
df2 = df.assign(clean_score=score)
raw_n = round(float(df2[df2["block"] == "North"]["clean_score"].mean()), 2)
ded2 = df2.drop_duplicates()
fix_n = round(float(ded2[ded2["block"] == "North"]["clean_score"].mean()), 2)
print(raw_n, fix_n)

print("=== Closing pipeline ===")
pipe = df.drop_duplicates(keep="first")
pipe = pipe.dropna(subset=["inspected"]).copy()
s = pd.to_numeric(pipe["clean_score"], errors="coerce")
pipe["clean_score"] = s.fillna(s.median())
print(int(pipe.shape[0]))
print(round(float(pipe["clean_score"].mean()), 2))