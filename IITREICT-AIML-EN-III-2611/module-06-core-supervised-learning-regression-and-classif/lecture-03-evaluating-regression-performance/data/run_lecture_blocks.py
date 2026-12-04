"""Run lecture Python blocks in cumulative namespace (verification helper)."""
import io
import re
import sys
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
text = (ROOT / "lecture-script.md").read_text(encoding="utf-8")
blocks = []
lines = text.splitlines()
i = 0
while i < len(lines):
    if lines[i].startswith("```python"):
        body = []
        i += 1
        while i < len(lines) and not lines[i].startswith("```"):
            body.append(lines[i])
            i += 1
        blocks.append("\n".join(body))
    i += 1

ns = {"__name__": "__main__"}
import os

os.chdir(ROOT)
for n, code in enumerate(blocks, 1):
    buf = io.StringIO()
    with redirect_stdout(buf):
        exec(compile(code, f"block_{n}", "exec"), ns)
    print(f"--- block {n} ---")
    print(buf.getvalue().rstrip())