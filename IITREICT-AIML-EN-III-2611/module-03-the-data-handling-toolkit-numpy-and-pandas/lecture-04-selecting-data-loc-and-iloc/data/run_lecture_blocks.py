#!/usr/bin/env python3
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

import pandas as pd

df = pd.read_csv("data/hostel_room_scores.csv")
blocks = df["block"].tolist()
print("=== T1 list slice ===")
print(blocks[0], blocks[2])
print(blocks[1:3])

print("=== T1 label vs position ===")
print(df.loc[0, "room"])
print(df.iloc[0, 0])

print("=== T2 loc single cell ===")
print(df.loc[5, "block"])

print("=== T2 loc row filter ===")
row = df.loc[df["room"] == "H005"].iloc[0]
print(row["block"], int(row["clean_score"]))

print("=== T2 loc block slice ===")
north = df.loc[df["block"] == "North", ["block", "clean_score"]]
print(int(north.shape[0]))

print("=== T3 iloc cell ===")
print(df.iloc[2, 2])

print("=== T3 iloc block ===")
print(df.iloc[0:2, 0:3].shape)

print("=== T3 iloc last row ===")
print(df.iloc[-1, 0])

print("=== T4 boolean filter ===")
hi = df.loc[df["clean_score"] >= 90, "room"]
print(int(hi.shape[0]))
print(hi.iloc[0])

print("=== T4 targeted slice ===")
east_ok = df.loc[
    (df["block"] == "East") & (df["inspected"] == True),
    ["room", "clean_score"],
]
print(east_ok.shape[0], east_ok["room"].iloc[0])

print("=== Closing east mean ===")
east = df.loc[df["block"] == "East", "clean_score"]
print(round(float(east.mean()), 2))