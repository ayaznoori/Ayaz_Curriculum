#!/usr/bin/env python3
import io
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

import pandas as pd

print("=== T1 load ===")
import pandas as pd
rooms = pd.read_csv("data/hostel_room_scores.csv")
print(rooms.shape[0], rooms.shape[1], rooms.columns[0])

print("=== T1 extend path ===")
print(rooms.iloc[0]["room"], int(rooms.iloc[0]["clean_score"]))

print("=== T2 head shape ===")
print(rooms.head(3)["room"].tolist())
print(rooms.shape)

print("=== T2 info snippet ===")
buf = io.StringIO()
rooms.info(buf=buf)
for line in buf.getvalue().splitlines():
    if "entries" in line or "clean_score" in line:
        print(line.strip())

print("=== T2 describe ===")
d = rooms.describe()
print(int(d.loc["count", "clean_score"]), round(d.loc["mean", "clean_score"], 1))

print("=== T3 dtypes issues ===")
print(str(rooms.dtypes["inspected"]), rooms["block"].nunique())
multi = rooms.groupby("room")["block"].nunique().max()
print(int(multi), int(rooms["clean_score"].min()))

print("=== T3 extend low score ===")
low = rooms.loc[rooms["clean_score"] < 60, "inspected"].sum()
print(int(low))

print("=== T4 zomato style load ===")
eats = pd.read_csv("data/campus_eats_listings.csv")
print(eats.shape[0], eats.columns[2], round(eats["rating"].mean(), 2))

print("=== T4 head votes ===")
print(eats.head(2)[["outlet_name", "rating"]].to_string(index=False))

print("=== closing ===")
print(rooms.shape, round(rooms["clean_score"].mean(), 1))