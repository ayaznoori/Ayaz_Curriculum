import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
import pandas as pd
import seaborn as sns
df = pd.read_csv("data/blinkit_zone_deliveries.csv")
print("=== T1 scatter ===")
print(int(df.shape[0]))
print(round(float(df["delivery_min"].corr(df["order_value_inr"])), 3))
print("=== T2 cat bar ===")
top = df.groupby("category")["delivery_min"].mean().idxmax()
print(top)
print("=== T3 count ===")
print(int(df["zone"].nunique()))
print("=== T4 pick ===")
print("scatter" if df["delivery_min"].corr(df["order_value_inr"]) < 0.3 else "line")
print("=== Closing ===")
print(int((df["on_time"]=="yes").sum()))
