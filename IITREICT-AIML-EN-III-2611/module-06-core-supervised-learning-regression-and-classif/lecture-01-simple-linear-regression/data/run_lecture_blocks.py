#!/usr/bin/env python3
"""Run all lecture-script code blocks — cab_eta_extra_minutes.csv."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "cab_eta_extra_minutes.csv"


def main() -> None:
    df = pd.read_csv(DATA)
    tr, te = df.iloc[:72], df.iloc[72:]
    x_tr = tr[["distance_km"]]
    y_tr = tr["extra_eta_min"]
    x_te = te[["distance_km"]]
    y_te = te["extra_eta_min"]

    print("=== T1 corr ===")
    print(tr["distance_km"].corr(tr["extra_eta_min"]).round(3))

    print("=== T2 fit ===")
    m = LinearRegression().fit(x_tr, y_tr)
    print(round(m.coef_[0], 4), round(m.intercept_, 3))

    print("=== T3 slope ===")
    print(round(m.coef_[0], 2), round(m.intercept_, 2))

    print("=== T4 predict sample ===")
    pred = m.predict(x_te)
    print(round(float(pred[0]), 2), round(float(y_te.iloc[0]), 2))
    print("=== T4 MAE R2 test ===")
    print(round(mean_absolute_error(y_te, pred), 3), round(r2_score(y_te, pred), 3))

    print("=== Closing train vs all ===")
    mall = LinearRegression().fit(df[["distance_km"]], df["extra_eta_min"])
    print(round(m.coef_[0], 4), round(mall.coef_[0], 4))

    print("=== T2 new trip ===")
    new_x = pd.DataFrame({"distance_km": [5.5]})
    print(round(float(m.predict(new_x)[0]), 2))

    print("=== T4 worst residual ===")
    resid = np.abs(y_te.to_numpy() - pred)
    print(int(resid.argmax()) + 72, round(float(resid.max()), 2))

    pred_bad = 3.8 * te["distance_km"]
    print("=== Outcome MAE bad vs good ===")
    print(round(mean_absolute_error(y_te, pred_bad), 3), round(mean_absolute_error(y_te, pred), 3))


if __name__ == "__main__":
    main()