"""Mentor tool, seed 261106. Builds campus_snack_analytics.sql for Subqueries, CTEs, and Window lectures."""
from __future__ import annotations

import re
from datetime import date, timedelta
from pathlib import Path

JOIN_SQL = Path(__file__).resolve().parents[2] / (
    "lecture-05-joins-i-inner-and-left-by-intuition/data/campus_snack_joins.sql"
)
OUT_SQL = Path(__file__).resolve().parent / "campus_snack_analytics.sql"
OUT_CSV = Path(__file__).resolve().parent / "campus_snack_orders.csv"

INSERT_RE = re.compile(
    r"INSERT INTO campus_snack_orders VALUES \((\d+), '([^']*)', (\d+), (\d+), "
    r"'([^']*)', '([^']*)', (NULL|'[^']*')\);"
)


def shift_date(order_id: int, order_date: str) -> str:
    d = date.fromisoformat(order_date)
    bucket = order_id % 10
    if bucket == 0:
        d = d.replace(month=10, day=min(d.day, 28))
    elif bucket == 1:
        d = d.replace(month=12, day=min(d.day, 28))
    return d.isoformat()


def student_roll(order_id: int) -> str:
    return f"STU-{(order_id % 24) + 1:02d}"


def main() -> None:
    raw = JOIN_SQL.read_text(encoding="utf-8")
    rows: list[tuple] = []
    for m in INSERT_RE.finditer(raw):
        oid = int(m.group(1))
        note = m.group(7)
        rows.append(
            (
                oid,
                m.group(2),
                int(m.group(3)),
                int(m.group(4)),
                m.group(5),
                shift_date(oid, m.group(6)),
                note,
                student_roll(oid),
            )
        )
    if len(rows) != 120:
        raise SystemExit(f"expected 120 order rows, got {len(rows)}")

    parts = [
        "DROP TABLE IF EXISTS campus_snack_orders;",
        """CREATE TABLE campus_snack_orders (
  order_id INTEGER PRIMARY KEY,
  snack_name TEXT NOT NULL,
  qty INTEGER NOT NULL,
  unit_price_rupees INTEGER NOT NULL,
  block_code TEXT NOT NULL,
  order_date TEXT NOT NULL,
  special_note TEXT,
  student_roll TEXT NOT NULL
);""",
    ]
    for r in rows:
        note_sql = "NULL" if r[6] == "NULL" else r[6]
        parts.append(
            "INSERT INTO campus_snack_orders VALUES "
            f"({r[0]}, '{r[1]}', {r[2]}, {r[3]}, '{r[4]}', '{r[5]}', {note_sql}, '{r[7]}');"
        )

    extra = raw.split("DROP TABLE IF EXISTS campus_snack_menu;", 1)[1]
    parts.append("DROP TABLE IF EXISTS campus_snack_menu;" + extra)

    OUT_SQL.write_text("\n".join(parts) + "\n", encoding="utf-8")

    csv_lines = [
        "order_id,snack_name,qty,unit_price_rupees,block_code,order_date,special_note,student_roll"
    ]
    for r in rows:
        note = "" if r[6] == "NULL" else r[6].strip("'")
        csv_lines.append(
            f"{r[0]},{r[1]},{r[2]},{r[3]},{r[4]},{r[5]},{note},{r[7]}"
        )
    OUT_CSV.write_text("\n".join(csv_lines) + "\n", encoding="utf-8")
    print(f"wrote {OUT_SQL.name} and {OUT_CSV.name} ({len(rows)} rows)")


if __name__ == "__main__":
    main()