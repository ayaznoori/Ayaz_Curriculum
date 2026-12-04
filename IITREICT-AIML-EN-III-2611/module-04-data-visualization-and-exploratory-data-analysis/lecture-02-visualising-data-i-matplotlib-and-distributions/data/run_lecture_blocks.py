import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/campus_delivery_stats.csv")
print("=== T1 bar ===")
counts = df["zone"].value_counts().sort_index()
print(counts.index[0], int(counts.iloc[0]))
print("=== T2 hist ===")
print(int((df["delivery_minutes"] < 20).sum()))
print(round(float(df["delivery_minutes"].median()), 1))
print("=== T2 box ===")
zones = sorted(df["zone"].unique())
print(zones[-1])
print("=== T3 label ===")
print(df.groupby("zone")["delivery_minutes"].mean().idxmax())
print("=== T3 rain ===")
print(int(df.groupby("rain_flag")["delivery_minutes"].median()[1]))
print("=== T4 read ===")
print(df.loc[df["delivery_minutes"] > 33].shape[0])
print("=== Closing ===")
print(round(float(df["delivery_minutes"].mean()), 2))
print(int((df["delivery_minutes"] <= 28).sum()))