"""Build a .ipynb from a plain-text source file -- no string escaping needed.

Source format: cells separated by marker lines

    <<<md>>>
    # A heading
    <<<code>>>
    print("hello")

    python3 tools/nbsrc.py notebooks/src/01_foo.src notebooks/01_foo.ipynb
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from nbwrite import write_notebook  # noqa: E402

MARK = re.compile(r"^<<<(md|code)>>>\s*$", re.M)


def parse(text):
    parts = MARK.split(text)
    cells = []
    # parts = [preamble, kind, body, kind, body, ...]
    for kind, body in zip(parts[1::2], parts[2::2]):
        body = body.strip("\n")
        if body.strip():
            cells.append(("markdown" if kind == "md" else "code", body))
    return cells


if __name__ == "__main__":
    src, out = Path(sys.argv[1]), Path(sys.argv[2])
    n = write_notebook(out, parse(src.read_text()))
    print(f"{n} cells -> {out.name}")
