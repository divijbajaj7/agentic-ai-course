"""Build the Thinklytics AI deck.

    python3 build/build_deck.py

Regenerates the pptx from scratch every time. Edit theme.py for look,
slides_a.py / slides_b.py for content.
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from pptx import Presentation  # noqa: E402

import slides_a  # noqa: E402
import slides_b  # noqa: E402
import theme  # noqa: E402

OUT = HERE.parent / "AI Agents for Engineers - Thinklytics AI - Session 1.pptx"

SLIDES = [
    # 00 open
    slides_a.s01_title, slides_a.s02_presenter, slides_a.s03_shipped,
    slides_a.s04_agenda, slides_a.s05_is_isnot,
    # 01 what is an agent
    slides_a.s06_div1, slides_a.s07_definition, slides_a.s08_goals,
    slides_a.s09_llm_vs_agent, slides_a.s10_four_pillars, slides_a.s11_planning,
    slides_a.s12_tools_exec, slides_a.s13_promise_risk,
    # 02 anatomy
    slides_a.s14_div2, slides_a.s15_brain, slides_a.s16_model_choice,
    slides_a.s17_planning_deep, slides_a.s18_tools_deep, slides_a.s19_memory_deep,
    slides_a.s20_exec_deep, slides_a.s21_composite,
    # 03 proof
    slides_a.s22_job_post, slides_a.s23_billboard, slides_a.s24_swebench,
    slides_a.s25_autonomy_truth,
    # 04 patterns
    slides_a.s26_div4, slides_a.s27_p1, slides_a.s28_p2, slides_a.s29_p3,
    slides_a.s30_p4, slides_a.s31_p5, slides_a.s32_ladder,
    # 05 crewai + case study
    slides_b.s33_div5, slides_b.s34_crewai_60s, slides_b.s35_blocks,
    slides_b.s36_process, slides_b.s37_case_problem, slides_b.s38_crew_design,
    slides_b.s39_demo, slides_b.s40_demo_debrief,
    # 06 coding agents
    slides_b.s41_cursor, slides_b.s42_cursor_tips, slides_b.s43_claude_code,
    slides_b.s44_claude_code_tips,
    # 07 wrap
    slides_b.s45_strategy, slides_b.s46_close,
]


def main():
    slides_a.ASSETS = HERE / "assets"
    slides_b.ASSETS = HERE / "assets"

    prs = Presentation()
    prs.slide_width = theme.W
    prs.slide_height = theme.H
    deck = theme.Deck(prs)

    for fn in SLIDES:
        fn(deck)

    prs.core_properties.title = "AI Agents for Engineers — From Concepts to a Working Crew"
    prs.core_properties.author = "Divij Bajaj · Thinklytics AI"
    prs.core_properties.comments = "Session 1. Built from build/build_deck.py."

    prs.save(OUT)
    size_mb = OUT.stat().st_size / 1e6
    print(f"{len(prs.slides.__iter__.__self__._sldIdLst)} slides -> {OUT.name}  ({size_mb:.1f} MB)")


if __name__ == "__main__":
    main()
