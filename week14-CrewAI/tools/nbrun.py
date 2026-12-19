"""Execute a notebook's code cells the way Jupyter would: top-level await,
%%writefile, and %pip skipped. Used to verify notebooks before class.

    python3 tools/nbrun.py notebooks/01_foo.ipynb [--skip-pattern REGEX] [--input y]
"""
import ast
import asyncio
import builtins
import json
import re
import sys
import time
from pathlib import Path


def main():
    nb_path = Path(sys.argv[1]).resolve()
    skip = None
    answers = []
    args = sys.argv[2:]
    for i, a in enumerate(args):
        if a == "--skip-pattern":
            skip = re.compile(args[i + 1])
        if a == "--input":
            answers = args[i + 1].split(",")
    # stub input() so approval prompts are scriptable
    it = iter(answers or ["y"] * 100)
    builtins.input = lambda prompt="": (print(prompt, end=""), next(it, "y"))[1]

    import os
    os.chdir(nb_path.parent)
    cells = [("".join(c["source"])) for c in json.loads(nb_path.read_text())["cells"]
             if c["cell_type"] == "code"]
    ns = {"__name__": "__main__"}

    async def run():
        for i, src in enumerate(cells):
            s = src.lstrip()
            if s.startswith("%pip") or s.startswith("!pip"):
                continue
            if skip and skip.search(src):
                print(f"\n########## cell {i} SKIPPED")
                continue
            if s.startswith("%%writefile"):
                first, _, body = s.partition("\n")
                Path(first.split()[1]).write_text(body)
                print(f"\n########## cell {i} ok (wrote {first.split()[1]})")
                continue
            t0 = time.time()
            try:
                code = compile(src, f"<cell {i}>", "exec", flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
                r = eval(code, ns)
                if asyncio.iscoroutine(r):
                    await r
                print(f"\n########## cell {i} ok ({time.time() - t0:.1f}s)")
            except Exception as e:
                print(f"\n########## cell {i} FAILED: {type(e).__name__}: {e}")
                import traceback
                traceback.print_exc()
                sys.exit(1)

    asyncio.run(run())
    print("\nALL CELLS PASSED")


if __name__ == "__main__":
    main()
