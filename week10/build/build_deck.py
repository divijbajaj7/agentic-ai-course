"""Build the Week 10 deck — Agentic AI (session 1) + MCP (session 2).

    python3 week10/build/build_deck.py

Regenerates the pptx from scratch every time. Edit theme.py for look,
slides_s1.py / slides_s2.py for content.
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from pptx import Presentation  # noqa: E402

import slides_s1  # noqa: E402
import theme  # noqa: E402

try:
    import slides_s2  # noqa: E402
except ImportError:
    slides_s2 = None

OUT = HERE.parent / "Agentic AI and MCP - Week 10.pptx"


def _builders(mod):
    """Every s<NN>_* function in the module, in declaration order."""
    import inspect
    fns = [(name, fn) for name, fn in vars(mod).items()
           if name.startswith("s") and len(name) > 2 and name[1:3].isdigit()
           and inspect.isfunction(fn)]
    return [fn for _, fn in sorted(fns, key=lambda kv: (
        int(kv[0][1:3]), inspect.getsourcelines(kv[1])[1]))]


def main():
    slides_s1.ASSETS = HERE / "assets"
    if slides_s2:
        slides_s2.ASSETS = HERE / "assets"

    prs = Presentation()
    prs.slide_width = theme.W
    prs.slide_height = theme.H
    deck = theme.Deck(prs)

    order = _builders(slides_s1)
    n1 = len(order)
    if slides_s2:
        order += _builders(slides_s2)

    for fn in order:
        fn(deck)

    prs.core_properties.title = "Agentic AI and MCP — Week 10"
    prs.core_properties.comments = "Sessions 1 and 2. Built from build/build_deck.py."

    prs.save(OUT)
    size_mb = OUT.stat().st_size / 1e6
    total = len(order)
    print(f"session 1: {n1} slides")
    print(f"session 2: {total - n1} slides")
    print(f"total    : {total} slides -> {OUT.name}  ({size_mb:.1f} MB)")


if __name__ == "__main__":
    main()
