import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("data/blinkit_zone_deliveries.csv")
print("=== T1 bar ===")
counts = df["zone"].value_counts().sort_index()
print(counts.index[0], int(counts.iloc[0]))
print("=== T2 hist ===")
print(int((df["delivery_min"] < 20).sum()))
print(round(float(df["delivery_min"].median()), 1))
print("=== T3 label ===")
top_zone = df.groupby("zone")["delivery_min"].mean().idxmax()
print(top_zone)
print("=== T4 read ===")
slow = df.loc[df["delivery_min"] > 25].shape[0]
print(slow)
print("=== Closing ===")
print(round(float(df["delivery_min"].mean()), 2))
print(int((df["on_time"] == "yes").sum()))
