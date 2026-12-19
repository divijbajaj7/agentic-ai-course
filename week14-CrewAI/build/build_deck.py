"""Build the Week 14 deck.   python3 build/build_deck.py"""
import inspect
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from pptx import Presentation  # noqa: E402
import theme  # noqa: E402
import slides_s1  # noqa: E402
try:
    import slides_s2  # noqa: E402
except ImportError:
    slides_s2 = None

OUT = HERE.parent / "CrewAI - Week 14.pptx"


def builders(mod):
    fns = [(n, f) for n, f in vars(mod).items()
           if n.startswith("s") and n[1:3].isdigit() and inspect.isfunction(f)]
    return [f for _, f in sorted(fns, key=lambda kv: int(kv[0][1:3]))]


def main():
    prs = Presentation()
    prs.slide_width, prs.slide_height = theme.W, theme.H
    deck = theme.Deck(prs)
    order = builders(slides_s1)
    n1 = len(order)
    if slides_s2:
        order += builders(slides_s2)
    for fn in order:
        fn(deck)
    prs.core_properties.title = "CrewAI - Week 14"
    prs.save(OUT)
    print(f"session 1: {n1} · session 2: {len(order) - n1} · total {len(order)} -> {OUT.name}")


if __name__ == "__main__":
    main()
