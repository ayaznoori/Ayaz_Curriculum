"""Add optional special_note (NULL on 8 rows) to campus_snack_orders for filtering demos."""
import shutil
from pathlib import Path

BASE = Path(__file__).resolve().parent
SRC = (
    BASE.parent.parent
    / "lecture-01-databases-and-the-sql-landscape-select-basics/data/campus_snack_orders.sql"
)
NULL_IDS = {14, 28, 55, 67, 88, 101, 110, 115}
NOTES = {
    2: "birthday tray",
    7: "extra hot",
    16: "no onion",
    22: "study night",
    34: "jain prep",
    50: "block captain",
    71: "late batch",
    99: "festival pack",
}


def parse_inserts(text: str):
    rows = []
    for line in text.splitlines():
        if not line.startswith("INSERT INTO"):
            continue
        inner = line.split("VALUES", 1)[1].strip().rstrip(";").strip()
        inner = inner.strip("()")
        parts = [p.strip().strip("'") for p in inner.split(",")]
        order_id = int(parts[0])
        rows.append(parts)
    return rows


def main():
    raw = SRC.read_text(encoding="utf-8")
    rows = parse_inserts(raw)
    out_lines = [
        "DROP TABLE IF EXISTS campus_snack_orders;",
        "CREATE TABLE campus_snack_orders (",
        "  order_id INTEGER PRIMARY KEY,",
        "  snack_name TEXT NOT NULL,",
        "  qty INTEGER NOT NULL,",
        "  unit_price_rupees INTEGER NOT NULL,",
        "  block_code TEXT NOT NULL,",
        "  order_date TEXT NOT NULL,",
        "  special_note TEXT",
        ");",
    ]
    for parts in rows:
        oid = int(parts[0])
        note = None
        if oid in NULL_IDS:
            note = None
        elif oid in NOTES:
            note = NOTES[oid]
        else:
            note = "standard"
        vals = [
            parts[0],
            f"'{parts[1]}'",
            parts[2],
            parts[3],
            f"'{parts[4]}'",
            f"'{parts[5]}'",
            "NULL" if note is None else f"'{note}'",
        ]
        out_lines.append(
            "INSERT INTO campus_snack_orders VALUES (" + ", ".join(vals) + ");"
        )
    sql_path = BASE / "campus_snack_orders.sql"
    sql_path.write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    for dest_dir in (
        BASE.parent.parent / "lecture-04-sorting-limiting-aliases-and-string-and-date-fu/data",
        BASE.parent.parent / "lecture-05-aggregations-group-by-and-having/data",
    ):
        dest_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(sql_path, dest_dir / "campus_snack_orders.sql")
    print("wrote", sql_path, len(rows), "rows")


if __name__ == "__main__":
    main()