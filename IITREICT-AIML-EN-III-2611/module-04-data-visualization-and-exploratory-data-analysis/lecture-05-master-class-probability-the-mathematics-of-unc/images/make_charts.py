"""Charts from campus_wellness_screenings.csv — dpi 200."""
import csv
from pathlib import Path

import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent.parent / "data" / "campus_wellness_screenings.csv"
OUT = Path(__file__).resolve().parent


def load():
    with BASE.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def chart01(rows):
    n = len(rows)
    fever = sum(int(r["has_fever"]) for r in rows)
    cough = sum(int(r["has_cough"]) for r in rows)
    neither = sum(1 for r in rows if not int(r["has_fever"]) and not int(r["has_cough"]))
    labels = ["Fever", "Cough", "Neither symptom"]
    counts = [fever, cough, neither]
    fig, ax = plt.subplots(figsize=(9, 4.5))
    bars = ax.bar(labels, counts, color=["#2563eb", "#16a34a", "#94a3b8"])
    ax.set_ylabel("Students (count)")
    ax.set_title(f"Event sizes in sample space (N={n} screenings)")
    for b, c in zip(bars, counts):
        ax.text(b.get_x() + b.get_width() / 2, c + 1, str(c), ha="center", fontsize=10)
    ax.set_ylim(0, max(counts) + 8)
    fig.tight_layout()
    fig.savefig(OUT / "01_event_counts.png", dpi=200)
    plt.close(fig)


def chart02(rows):
    n = len(rows)
    fever = sum(int(r["has_fever"]) for r in rows)
    cough = sum(int(r["has_cough"]) for r in rows)
    both = sum(1 for r in rows if int(r["has_fever"]) and int(r["has_cough"]))
    union = fever + cough - both
    labels = ["Fever only", "Cough only", "Both", "Union fever∨cough"]
    counts = [fever - both, cough - both, both, union]
    fig, ax = plt.subplots(figsize=(9, 4.5))
    colors = ["#2563eb", "#16a34a", "#7c3aed", "#dc2626"]
    bars = ax.bar(labels, counts, color=colors)
    ax.set_ylabel("Students (count)")
    ax.set_title("Inclusion–exclusion for P(fever or cough)")
    for b, c in zip(bars, counts):
        ax.text(b.get_x() + b.get_width() / 2, c + 0.5, str(c), ha="center", fontsize=10)
    ax.set_ylim(0, max(counts) + 5)
    fig.tight_layout()
    fig.savefig(OUT / "02_or_union_counts.png", dpi=200)
    plt.close(fig)


def chart03(rows):
    cells = [
        (
            "Sick & +",
            sum(
                1
                for r in rows
                if int(r["has_rare_condition"]) and int(r["rapid_test_positive"])
            ),
        ),
        (
            "Sick & −",
            sum(
                1
                for r in rows
                if int(r["has_rare_condition"]) and not int(r["rapid_test_positive"])
            ),
        ),
        (
            "Well & +",
            sum(
                1
                for r in rows
                if not int(r["has_rare_condition"]) and int(r["rapid_test_positive"])
            ),
        ),
        (
            "Well & −",
            sum(
                1
                for r in rows
                if not int(r["has_rare_condition"]) and not int(r["rapid_test_positive"])
            ),
        ),
    ]
    labels = [c[0] for c in cells]
    counts = [c[1] for c in cells]
    fig, ax = plt.subplots(figsize=(9, 4.5))
    bars = ax.bar(labels, counts, color=["#dc2626", "#fca5a5", "#f59e0b", "#16a34a"])
    ax.set_ylabel("Students (count)")
    ax.set_title("Joint counts: condition × rapid test")
    ax.tick_params(axis="x", rotation=12)
    for b, c in zip(bars, counts):
        ax.text(b.get_x() + b.get_width() / 2, c + 1, str(c), ha="center", fontsize=10)
    ax.set_ylim(0, max(counts) + 15)
    fig.tight_layout()
    fig.savefig(OUT / "03_joint_test_counts.png", dpi=200)
    plt.close(fig)


def chart04():
    p_d = 0.01
    p_pos_d = 0.9
    p_pos_nd = 0.1
    post = (p_d * p_pos_d) / (p_d * p_pos_d + (1 - p_d) * p_pos_nd)
    labels = ["Before test\nP(sick)=1%", "After +\nP(sick|+)"]
    vals = [p_d * 100, post * 100]
    fig, ax = plt.subplots(figsize=(9, 4.5))
    bars = ax.bar(labels, vals, color=["#94a3b8", "#2563eb"])
    ax.set_ylabel("Percent (%)")
    ax.set_title("Bayes update: rare disease with 90% accurate test")
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.5, f"{v:.2f}%", ha="center", fontsize=10)
    ax.set_ylim(0, max(vals) + 8)
    fig.tight_layout()
    fig.savefig(OUT / "04_bayes_posterior_bar.png", dpi=200)
    plt.close(fig)


def chart05(rows):
    pos = sum(int(r["rapid_test_positive"]) for r in rows)
    pos_sick = sum(
        1 for r in rows if int(r["has_rare_condition"]) and int(r["rapid_test_positive"])
    )
    naive = 0.9
    actual = pos_sick / pos
    labels = ["Naive\n(test accuracy)", "Actual\nP(sick|+)"]
    vals = [naive * 100, actual * 100]
    fig, ax = plt.subplots(figsize=(9, 4.5))
    bars = ax.bar(labels, vals, color=["#f59e0b", "#2563eb"])
    ax.set_ylabel("Percent (%)")
    ax.set_title("Campus file: positive test does not mean 90% sick")
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 1, f"{v:.1f}%", ha="center", fontsize=10)
    ax.set_ylim(0, 100)
    fig.tight_layout()
    fig.savefig(OUT / "05_positive_means_compare.png", dpi=200)
    plt.close(fig)


def main():
    rows = load()
    chart01(rows)
    chart02(rows)
    chart03(rows)
    chart04()
    chart05(rows)
    print("saved charts to", OUT)


if __name__ == "__main__":
    main()