"""Build the Week 12 deck.   python3 week12/build/build_deck.py"""
import inspect
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from pptx import Presentation  # noqa: E402
import theme  # noqa: E402
import importlib

MODULES = []
for name in ("slides_s1", "slides_s2", "slides_s3"):
    try:
        MODULES.append(importlib.import_module(name))
    except ModuleNotFoundError:
        pass

OUT = HERE.parent / "LangChain - Week 12.pptx"


def builders(mod):
    fns = [(n, f) for n, f in vars(mod).items()
           if n.startswith("s") and n[1:3].isdigit() and inspect.isfunction(f)]
    return [f for _, f in sorted(fns, key=lambda kv: int(kv[0][1:3]))]


def main():
    prs = Presentation()
    prs.slide_width, prs.slide_height = theme.W, theme.H
    deck = theme.Deck(prs)
    order, counts = [], []
    for mod in MODULES:
        fns = builders(mod)
        counts.append(len(fns))
        order += fns
    for fn in order:
        fn(deck)
    prs.core_properties.title = "LangChain — Week 12"
    prs.save(OUT)
    per = " · ".join(f"S{i + 1}: {n}" for i, n in enumerate(counts))
    print(f"{per} · total {len(order)} -> {OUT.name}")


if __name__ == "__main__":
    main()
