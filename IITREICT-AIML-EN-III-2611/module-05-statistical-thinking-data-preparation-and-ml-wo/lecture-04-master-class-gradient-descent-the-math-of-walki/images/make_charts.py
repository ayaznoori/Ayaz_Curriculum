#!/usr/bin/env python3
"""Charts from cab_eta_extra_minutes.csv — dpi 200."""
from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA = ROOT.parent / "data" / "cab_eta_extra_minutes.csv"
DPI = 200


def mse_grad(w: float, x: np.ndarray, y: np.ndarray) -> tuple[float, float]:
    err = w * x - y
    return float(np.mean(err**2)), float(2 * np.mean(x * err))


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
    x = df["distance_km"].to_numpy(dtype=float)
    y = df["extra_eta_min"].to_numpy(dtype=float)
    w_star = float((x * y).sum() / (x * x).sum())

    fig, ax = plt.subplots(figsize=(9, 5))
    grid = np.linspace(1.0, 4.0, 31)
    losses = [mse_grad(float(w), x, y)[0] for w in grid]
    ax.plot(grid, losses, color="#2563eb", linewidth=2)
    ax.axvline(2.5, color="#16a34a", linestyle="--", label="grid min near 2.5")
    ax.scatter([w_star], [mse_grad(w_star, x, y)[0]], color="#dc2626", zorder=5, label="data minimum")
    ax.set_xlabel("weight w (minutes per km)")
    ax.set_ylabel("mean squared error L(w)")
    ax.set_title("Error curve for Ola-style extra ETA weight")
    ax.legend(loc="upper right")
    fig.tight_layout()
    fig.savefig(ROOT / "01_loss_curve.png", dpi=DPI)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(9, 5))
    labels = ["w=2.5\n(near bottom)", "w=3.8\n(too high)"]
    grads = [mse_grad(2.5, x, y)[1], mse_grad(3.8, x, y)[1]]
    colors = ["#16a34a", "#dc2626"]
    ax.bar(labels, grads, color=colors)
    ax.axhline(0, color="#64748b", linewidth=1)
    ax.set_ylabel("gradient dL/dw")
    ax.set_title("Gradient sign decides step direction")
    fig.tight_layout()
    fig.savefig(ROOT / "02_gradient_sign.png", dpi=DPI)
    plt.close(fig)

    path = gd_path(3.8, 0.01, x, y, 6)
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot(range(len(path)), path, marker="o", color="#7c3aed")
    ax.axhline(w_star, color="#16a34a", linestyle="--", label="minimum weight")
    ax.set_xlabel("gradient descent step")
    ax.set_ylabel("weight w")
    ax.set_title("Six small steps from w=3.8 with learning rate 0.01")
    ax.legend()
    fig.tight_layout()
    fig.savefig(ROOT / "03_weight_path.png", dpi=DPI)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(9, 5))
    for alpha, color in ((0.003, "#2563eb"), (0.01, "#16a34a"), (0.05, "#dc2626")):
        p = gd_path(3.8, alpha, x, y, 10)
        ax.plot(range(len(p)), p, marker="o", label=f"alpha={alpha}", color=color)
    ax.axhline(w_star, color="#64748b", linestyle="--")
    ax.set_xlabel("step")
    ax.set_ylabel("weight w")
    ax.set_title("Learning rate too small, just right, or too large")
    ax.legend()
    fig.tight_layout()
    fig.savefig(ROOT / "04_learning_rate_paths.png", dpi=DPI)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(9, 5))
    loss_path = [mse_grad(w, x, y)[0] for w in gd_path(3.8, 0.01, x, y, 6)]
    ax.plot(range(len(loss_path)), loss_path, marker="o", color="#d97706")
    ax.set_xlabel("step")
    ax.set_ylabel("L(w)")
    ax.set_title("Error falls as weight walks downhill")
    fig.tight_layout()
    fig.savefig(ROOT / "05_loss_vs_step.png", dpi=DPI)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.scatter(x, y, alpha=0.35, s=18, color="#2563eb", label="120 trips")
    xs = np.linspace(x.min(), x.max(), 50)
    ax.plot(xs, w_star * xs, color="#16a34a", linewidth=2, label=f"best line w={w_star:.2f}")
    ax.plot(xs, 3.8 * xs, color="#dc2626", linestyle="--", label="start w=3.8")
    ax.set_xlabel("distance_km")
    ax.set_ylabel("extra_eta_min")
    ax.set_title("Invented campus cab trips and one-weight prediction")
    ax.legend()
    fig.tight_layout()
    fig.savefig(ROOT / "06_scatter_fit.png", dpi=DPI)
    plt.close(fig)

    print("saved 6 charts in", ROOT)


if __name__ == "__main__":
    main()