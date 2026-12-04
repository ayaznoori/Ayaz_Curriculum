import os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import pandas as pd
df = pd.read_csv("data/blinkit_zone_deliveries.csv")
df["order_value_inr"] = pd.to_numeric(df["order_value_inr"], errors="coerce")
print("=== Q1 ===")
print(df.shape[0], int(df["order_value_inr"].isna().sum()))
print("=== Q2 ===")
print(df.groupby("zone")["delivery_min"].mean().idxmax())
print("=== Q3 ===")
print(int((df["on_time"]=="no").sum()))
print("=== Closing ===")
print(round(float(df["delivery_min"].median()),1))
