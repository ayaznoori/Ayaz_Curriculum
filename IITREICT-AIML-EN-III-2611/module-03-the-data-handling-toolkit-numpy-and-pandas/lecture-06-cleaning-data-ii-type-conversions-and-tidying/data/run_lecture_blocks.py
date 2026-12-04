#!/usr/bin/env python3
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

import pandas as pd

df = pd.read_csv("data/hostel_inspection_messy.csv")

print("=== T1 dtype score ===")
print(str(df["ScoreTxt"].dtype))

print("=== T1 dtype fee ===")
print(str(df["mess_fee_rupees"].dtype))

print("=== T2 dates ===")
dates = pd.to_datetime(df["InspectDt"], dayfirst=True, errors="coerce")
print(int(dates.isna().sum()))
print(str(dates.min())[:10])

print("=== T3 score parse ===")
score_raw = df["ScoreTxt"].astype(str).str.replace("pts", "", regex=False).str.strip()
scores = pd.to_numeric(score_raw, errors="coerce")
print(int(scores.isna().sum()))
print(round(float(scores.median()), 1))

print("=== T3 blocks ===")
blk = df["blk"].astype(str).str.strip().str.lower().str.replace(r"\s+", " ", regex=True)
print(int(blk.nunique()))
blk_map = {
    "east block": "East",
    "north block": "North",
    "north": "North",
    "south block": "South",
    "south blk": "South",
    "west block": "West",
    "west": "West",
}
std_blk = blk.map(blk_map)
print(int(std_blk.nunique()))
print(std_blk.value_counts().index[0])

print("=== T3 fees ===")
fee_raw = (
    df["mess_fee_rupees"]
    .astype(str)
    .str.replace("Rs", "", regex=False)
    .str.replace("INR", "", regex=False)
    .str.replace("/-", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.replace("--", "", regex=False)
    .str.strip()
)
fees = pd.to_numeric(fee_raw, errors="coerce")
print(int(fees.isna().sum()))

print("=== T4 tidy ===")
ren = {
    "RoomCode": "room_code",
    "blk": "block",
    "ScoreTxt": "score_text",
    "InspectDt": "inspect_date_raw",
    "mess_fee_rupees": "mess_fee_text",
}
tidy = df.rename(columns=ren).assign(
    clean_score=scores, block=std_blk, mess_fee=fees, inspected_on=dates
)
yn = tidy["re_inspect_flag"].astype(str).str.strip().str.upper().str.startswith("Y")
tidy["re_inspect_flag"] = yn.map({True: "Yes", False: "No"})
print(tidy.columns[0], tidy.columns[4])
print(int(tidy["clean_score"].notna().sum()), int(tidy["inspected_on"].notna().sum()))

print("=== Closing ===")
print(round(float(tidy["clean_score"].median()), 1), int(tidy.shape[0]))