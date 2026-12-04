#!/usr/bin/env python3
"""Run cumulative lecture blocks for output capture."""
from pathlib import Path

import pandas as pd
from sklearn.metrics import accuracy_score
from sklearn.tree import DecisionTreeClassifier, export_text

DATA = Path(__file__).resolve().parent / "delhivery_lane_manifest.csv"
FEATS = ["distance_km", "weight_kg", "is_cod"]
TARGET = "late_flag"
NS = {}


def run(label: str, code: str) -> None:
    print(f"=== {label} ===")
    NS.update(DATA=DATA, FEATS=FEATS, TARGET=TARGET)
    exec(code, NS)


def main() -> None:
    NS.clear()
    run(
        "load",
        """
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
df = pd.read_csv(DATA)
print(len(df), df["late_flag"].mean())
""",
    )
    run(
        "tree_size",
        """
tr = df.iloc[:72]
m = DecisionTreeClassifier(random_state=42).fit(tr[FEATS], tr[TARGET])
print(m.tree_.node_count, m.get_depth())
""",
    )
    run(
        "train_val_acc",
        """
from sklearn.metrics import accuracy_score
tr, va = df.iloc[:72], df.iloc[72:96]
m = DecisionTreeClassifier(random_state=42).fit(tr[FEATS], tr[TARGET])
print(round(accuracy_score(tr[TARGET], m.predict(tr[FEATS])), 3), round(accuracy_score(va[TARGET], m.predict(va[FEATS])), 3))
""",
    )
    run(
        "depth3_val",
        """
from sklearn.metrics import accuracy_score
tr, va = df.iloc[:72], df.iloc[72:96]
m = DecisionTreeClassifier(max_depth=3, random_state=42).fit(tr[FEATS], tr[TARGET])
print(round(accuracy_score(va[TARGET], m.predict(va[FEATS])), 3))
""",
    )
    run(
        "root_rule",
        """
tr = df.iloc[:72]
m = DecisionTreeClassifier(max_depth=3, random_state=42).fit(tr[FEATS], tr[TARGET])
print(m.tree_.feature[0], round(m.tree_.threshold[0], 3))
""",
    )
    run(
        "text_rules",
        """
from sklearn.tree import export_text
tr = df.iloc[:72]
m = DecisionTreeClassifier(max_depth=3, random_state=42).fit(tr[FEATS], tr[TARGET])
print(export_text(m, feature_names=FEATS, max_depth=2).strip())
""",
    )
    run(
        "depth_curve",
        """
from sklearn.metrics import accuracy_score
tr, va = df.iloc[:72], df.iloc[72:96]
for d in (1, 2, 3, 4, 6, None):
    m = DecisionTreeClassifier(max_depth=d, random_state=42).fit(tr[FEATS], tr[TARGET])
    tag = "full" if d is None else d
    print(tag, round(accuracy_score(tr[TARGET], m.predict(tr[FEATS])), 3), round(accuracy_score(va[TARGET], m.predict(va[FEATS])), 3))
""",
    )
    print("=== closing ===")
    print("tree_readable", True)


if __name__ == "__main__":
    main()