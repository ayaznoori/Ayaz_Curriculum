#!/usr/bin/env python3
"""Run lecture code blocks in order (cumulative namespace)."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path(__file__).resolve().parent / "cab_eta_extra_minutes.csv"


def mse_grad(w: float, x: np.ndarray, y: np.ndarray) -> tuple[float, float]:
    pred = w * x
    err = pred - y
    loss = float(np.mean(err ** 2))
    grad = float(2 * np.mean(x * err))
    return loss, grad


def gd_path(w0: float, alpha: float, x: np.ndarray, y: np.ndarray, steps: int) -> list[float]:
    w = w0
    path = [w]
    for _ in range(steps):
        _, g = mse_grad(w, x, y)
        w = w - alpha * g
        path.append(w)
    return path


def main() -> None:
    df = pd.read_csv(DATA)
    n = len(df)
    x = df["distance_km"].to_numpy(dtype=float)
    y = df["extra_eta_min"].to_numpy(dtype=float)
    print("block1", n, round(float(x.mean()), 4), round(float(y.mean()), 4))

    w_star = float((x * y).sum() / (x * x).sum())
    grid = np.linspace(1.0, 4.0, 7)
    losses = [mse_grad(float(w), x, y)[0] for w in grid]
    idx_min = int(np.argmin(losses))
    print("block2_grid", [round(v, 4) for v in grid])
    print("block2_loss", [round(v, 4) for v in losses])
    print("block2_min_w", round(float(grid[idx_min]), 4), "w_star", round(w_star, 4))

    w_test = 3.8
    loss_t, grad_t = mse_grad(w_test, x, y)
    alpha = 0.01
    print("block3", round(loss_t, 4), round(grad_t, 4), "step", round(w_test - alpha * grad_t, 4))

    path = gd_path(3.8, 0.01, x, y, 6)
    print("block4_path", [round(v, 4) for v in path])
    print("block4_final_mse", round(mse_grad(path[-1], x, y)[0], 4))

    for alpha in (0.003, 0.01, 0.05):
        p = gd_path(3.8, alpha, x, y, 10)
        print("block5_alpha", alpha, "w_end", round(p[-1], 4))


if __name__ == "__main__":
    main()