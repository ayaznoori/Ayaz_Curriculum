#!/usr/bin/env python3
"""Mentor helper: run every ```python block of lecture-script.md in ONE shared namespace (like Colab cells)
from the lecture folder, then compare with (or fill) the pasted **Output** block.

Usage (from the lecture folder):
  python3 data/run_lecture_cells.py --check lecture-script.md   # exit 1 on any mismatch
  python3 data/run_lecture_cells.py --fill  lecture-script.md   # replace '@@' placeholders with real output

Learners do NOT use this file. Errors are printed the way Colab shows them: File "<cell>", line N.
"""
import contextlib
import io
import os
import sys
import traceback
from pathlib import Path

LECTURE_DIR = Path(__file__).resolve().parent.parent


def run_cell(code, ns):
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            exec(compile(code, "<cell>", "exec"), ns)
    except Exception as exc:  # noqa: BLE001
        tb = traceback.extract_tb(exc.__traceback__)
        line = next(f.lineno for f in tb if f.filename == "<cell>")
        buf.write("Traceback (most recent call last):\n")
        buf.write(f'  File "<cell>", line {line}, in <module>\n')
        buf.write(f"{type(exc).__name__}: {exc}\n")
    return buf.getvalue().rstrip("\n")


def cells(lines):
    i, n = 0, len(lines)
    while i < n:
        if lines[i].startswith("```python"):
            j = i + 1
            while not lines[j].startswith("```"):
                j += 1
            code = "\n".join(lines[i + 1 : j])
            k = j + 1
            while k < n and k < j + 6 and "**Output**" not in lines[k]:
                k += 1
            if k < n and "**Output**" in lines[k] and k < j + 6:
                s = k + 1
                while lines[s].strip() == "":
                    s += 1
                e = s + 1
                while not lines[e].startswith("```"):
                    e += 1
                yield code, s + 1, e
                i = e
            else:
                yield code, None, None
                i = j
        i += 1


def main(argv):
    if len(argv) != 3 or argv[1] not in ("--check", "--fill"):
        print(__doc__)
        return 2
    path = Path(argv[2]).resolve()
    lines = path.read_text(encoding="utf-8").split("\n")
    os.chdir(LECTURE_DIR)
    ns = {"__name__": "__main__"}
    ok = bad = 0
    edits = []
    for code, s, e in cells(lines):
        got = run_cell(code, ns)
        if s is None:
            continue
        have = "\n".join(lines[s:e])
        if argv[1] == "--fill":
            if have.strip() == "@@":
                edits.append((s, e, got.split("\n")))
        elif have.rstrip() == got.rstrip():
            ok += 1
        else:
            bad += 1
            print(f"MISMATCH output at line {s + 1}\n--- pasted\n{have}\n--- real\n{got}\n")
    if argv[1] == "--fill":
        for s, e, new in reversed(edits):
            lines[s:e] = new
        path.write_text("\n".join(lines), encoding="utf-8")
        print(f"filled {len(edits)} output blocks")
        return 0
    print(f"Python cells: {ok} match, {bad} mismatch")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
