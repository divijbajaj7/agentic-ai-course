"""Session 1 — Agentic AI fundamentals.

00 open · 01 three architectures · 02 what is an agent · 03 anatomy ·
04 demos · 05 patterns · 06 prompt & context · 07 measuring · 08 close
"""

from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

from theme import (
    AMBER, BG, BG_DEEP, CORAL, CYAN, CYAN_DEEP, MINT, PANEL, PANEL_HI, STROKE,
    STROKE_HI, TEXT, TEXT_DIM, TEXT_MUTE, VIOLET,
    BODY_Y, CONTENT_W, FONT, FONT_MONO, H, M_L, M_R, W,
    SZ_BODY, SZ_BODY_SM, SZ_DIVIDER, SZ_EYEBROW, SZ_HERO, SZ_LABEL, SZ_SUB, SZ_TITLE,
    arrow, badge, card, code_block, cols, diag_box, elbow_arrow, eyebrow, label,
    loop_arrow, meter, pill, plain_line, rect, subtitle, table, textbox, title,
    write, notes, _fill, _line,
)

ASSETS = None  # set by build_deck


def divider(deck, number, kicker, heading, blurb, accent=CYAN):
    s = deck.slide(bg=BG_DEEP)
    _, tf = textbox(s, M_L, Inches(2.55), Inches(2), Inches(0.5))
    write(tf, number, size=Pt(64), color=accent, bold=True, space_after=0, line_spacing=1.0)

    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, M_L, Inches(3.42), Inches(1.1), Pt(3))
    _fill(bar, accent)
    _line(bar, None)
    bar.shadow.inherit = False

    _, tf = textbox(s, M_L, Inches(3.7), Inches(9.6), Inches(0.9))
    write(tf, heading, size=SZ_DIVIDER, color=TEXT, bold=True, space_after=0, line_spacing=1.0)

    _, tf = textbox(s, M_L, Inches(4.72), Inches(8.4), Inches(0.7))
    write(tf, blurb, size=SZ_SUB, color=TEXT_DIM, space_after=0)

    eyebrow(s, M_L, Inches(2.2), kicker, color=TEXT_MUTE)
    return s


def _pillar_slide(deck, num, name, accent, lead, blocks, footer_line):
    s = deck.slide()
    title(s, name, eyebrow_text=f"Capability {num}", accent=accent)
    subtitle(s, lead)
    xs, w = cols(len(blocks), gap=Inches(0.3))
    for x, (lab, body) in zip(xs, blocks):
        card(s, x, BODY_Y + Inches(0.42), w, Inches(2.5), lab, body,
             accent=accent, body_size=SZ_BODY_SM, pad=Inches(0.26))
    _, tf = textbox(s, M_L, BODY_Y + Inches(3.24), CONTENT_W, Inches(0.9))
    write(tf, footer_line, size=SZ_BODY, color=TEXT_DIM, space_after=0)
    return s


def bullets(s, x, y, w, items, *, accent=CYAN, size=SZ_BODY, step=Inches(0.5),
            dot=Pt(5)):
    for t in items:
        d = s.shapes.add_shape(MSO_SHAPE.OVAL, x, y + Inches(0.1), dot, dot)
        _fill(d, accent)
        _line(d, None)
        d.shadow.inherit = False
        _, tf = textbox(s, x + Inches(0.32), y - Inches(0.02), w - Inches(0.32),
                        step + Inches(0.2))
        write(tf, t, size=size, color=TEXT_DIM, space_after=0)
        y += step
    return y


# =================================================================== 00 OPEN

def s01_title(deck):
    s = deck.slide(bg=BG_DEEP, chrome=False)

    for r in range(4):
        for c in range(9):
            d = s.shapes.add_shape(MSO_SHAPE.OVAL,
                                   Inches(8.9) + c * Inches(0.42),
                                   Inches(0.75) + r * Inches(0.42), Pt(5), Pt(5))
            _fill(d, CYAN if (r + c) % 5 == 0 else STROKE_HI)
            _line(d, None)
            d.shadow.inherit = False

    eyebrow(s, M_L, Inches(2.28), "Week 10  ·  Session 1 of 2", color=CYAN)

    _, tf = textbox(s, M_L, Inches(2.72), Inches(10.6), Inches(2.0))
    write(tf, ["Agentic AI",
               ("From models that answer to software that acts", {"color": TEXT_DIM})],
          size=SZ_HERO, color=TEXT, bold=True, space_after=Pt(2), line_spacing=1.06)

    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, M_L, Inches(5.02), Inches(1.6), Pt(3))
    _fill(bar, CYAN)
    _line(bar, None)
    bar.shadow.inherit = False

    _, tf = textbox(s, M_L, Inches(5.36), Inches(9.8), Inches(1.0))
    write(tf, ["Three hours. The four capabilities, the loop underneath them, and an "
               "agent built live from an empty notebook.",
               "Session 2 tomorrow: MCP and FastMCP."],
          size=SZ_SUB, color=TEXT_DIM, space_after=Pt(6))

    notes(s, """
OPEN (2 min). Frame before content: by the end of today they will have watched an
agent loop run on screen, in about forty lines of Python, with no framework hiding it.

Calibrate the room with two questions — who has called an LLM API from code, and who
has used Cursor or Claude Code in agent mode. That tells you how fast to move through
section 01.
""")


def s02_roadmap(deck):
    s = deck.slide()
    title(s, "Where this sits", eyebrow_text="The arc")
    subtitle(s, "Nine weeks of models that understand. Four weeks of systems that act.")

    phases = [
        ("Weeks 1–9", "Foundations", TEXT_MUTE,
         ["ANN · CNN · Encoder–decoder", "Transformers · ViT", "LLMs · Prompting",
          "RAG · Multimodal"], False),
        ("Week 10", "Agentic AI + MCP", CYAN,
         ["Agents: tools, memory,", "planning, action", "MCP + FastMCP"], True),
        ("Week 11", "OpenAI Agents SDK", VIOLET,
         ["Handoffs · guardrails", "Sessions · tracing", "Voice agents"], False),
        ("Week 12", "LangChain + MCP", MINT,
         ["Chains · agents", "CSV analyst · code review", "Agentic RAG"], False),
        ("Week 13", "LangGraph", AMBER,
         ["State · nodes · edges", "Self-repairing code agent", "Teams of agents"], False),
    ]
    xs, w = cols(5, gap=Inches(0.22))
    y = BODY_Y + Inches(0.46)
    for i, (x, (wk, name, accent, items, here)) in enumerate(zip(xs, phases)):
        h = Inches(3.5)
        rect(s, x, y, w, h, fill=PANEL_HI if here else PANEL,
             line=accent if here else STROKE, line_pt=1.5 if here else 1)
        b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, Pt(4 if here else 3))
        _fill(b, accent)
        _line(b, None)
        b.shadow.inherit = False

        label(s, x + Inches(0.22), y + Inches(0.3), w - Inches(0.44), wk.upper(),
              color=accent, size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
        _, tf = textbox(s, x + Inches(0.22), y + Inches(0.66), w - Inches(0.44), Inches(0.8))
        write(tf, name, size=Pt(16), color=TEXT, bold=True, space_after=0,
              line_spacing=1.1)
        _, tf = textbox(s, x + Inches(0.22), y + Inches(1.62), w - Inches(0.44), Inches(1.6))
        write(tf, items, size=Pt(11), color=TEXT_DIM, space_after=Pt(4))
        if here:
            badge(s, x + Inches(0.22), y + h - Inches(0.56), "you are here", color=CYAN)
        if i < 4:
            arrow(s, x + w + Inches(0.01), y + Inches(1.7), x + w + Inches(0.2),
                  y + Inches(1.7), color=STROKE_HI, pt=1.25)

    _, tf = textbox(s, M_L, y + Inches(3.78), CONTENT_W, Inches(0.4))
    write(tf, "Everything before this week made the model smarter. Everything from here "
              "gives it hands — and then takes responsibility for what it does with them.",
          size=SZ_BODY, color=CYAN, space_after=0)

    notes(s, """
ORIENTATION (3 min). Point at weeks 1–9 and name the through-line out loud: every one
of those weeks improved the *quality of an answer*. Nothing so far let the model do
anything.

Weeks 11–13 are all frameworks. Today is the week they learn what those frameworks
are wrapping — which is why today is framework-free on purpose.
""")


def s03_agenda(deck):
    s = deck.slide()
    title(s, "Three hours, eight moves", eyebrow_text="Agenda · Session 1")

    items = [
        ("01", "Three AI architectures", "20 min", "LLM-only, RAG, agent — and when each is the right answer", CYAN),
        ("02", "What an agent actually is", "25 min", "The definition, the four pillars, and the loop underneath", CYAN),
        ("03", "Anatomy", "30 min", "Planning, tools, memory, execution — one at a time, in depth", VIOLET),
        ("04", "Watch one run", "35 min", "n8n on the canvas, then an agent built live in a notebook", MINT),
        ("05", "Agentic patterns", "25 min", "Five rungs from basic responder to fully autonomous", MINT),
        ("06", "Prompt & context engineering", "20 min", "The shift from clever prompts to curated context", AMBER),
        ("07", "Measuring agents", "25 min", "Outcome vs trajectory, LLM-as-judge, human-in-the-loop", AMBER),
        ("08", "Wrap + Q&A", "30 min", "Best practices, and what MCP fixes tomorrow", CORAL),
    ]
    y = BODY_Y - Inches(0.1)
    h = Inches(0.6)
    for num, name, mins, blurb, accent in items:
        rect(s, M_L, y, CONTENT_W, h, fill=PANEL, line=STROKE)
        b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, M_L, y, Pt(3), h)
        _fill(b, accent)
        _line(b, None)
        b.shadow.inherit = False
        label(s, M_L + Inches(0.28), y + Inches(0.17), Inches(0.5), num,
              color=accent, size=SZ_BODY, align=PP_ALIGN.LEFT, bold=True)
        _, tf = textbox(s, M_L + Inches(0.82), y + Inches(0.16), Inches(3.5), Inches(0.32))
        write(tf, name, size=SZ_BODY, color=TEXT, bold=True, space_after=0)
        _, tf = textbox(s, M_L + Inches(4.5), y + Inches(0.18), Inches(1.0), Inches(0.3))
        write(tf, mins, size=SZ_BODY_SM, color=accent, font=FONT_MONO, space_after=0)
        _, tf = textbox(s, M_L + Inches(5.7), y + Inches(0.18), CONTENT_W - Inches(6.0),
                        Inches(0.32))
        write(tf, blurb, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
        y += h + Inches(0.06)

    notes(s, """
AGENDA (1 min). Do not read it. Point at 04 and say "that is the middle of the
session and it is the part you will remember", then point at 08 and promise the Q&A
is real time, not the last four minutes.

Most of the actual teaching happens on the board — tell them the deck is a map, not
the territory, so they stop trying to copy slides.
""")


# ====================================================== 01 THREE ARCHITECTURES

def s04_div1(deck):
    s = divider(deck, "01", "Section one · 20 minutes", "Three AI architectures",
                "Everything you have built so far, plus the one you have not — laid "
                "out as three pipelines.", accent=CYAN)
    notes(s, """
TRANSITION. Start here because they already own two-thirds of this slide. Do not
introduce agents as a new topic; introduce them as the third row of a table whose
first two rows they wrote themselves.
""")


def s05_three_arch(deck):
    s = deck.slide()
    title(s, "The same question, three architectures", eyebrow_text="Side by side")
    subtitle(s, "“What did our top competitor change in their pricing last week, and should we react?”")

    rows = [
        ("LLM-only", CYAN, ["Prompt", "LLM", "Answer"],
         "Knows nothing after training. Will answer anyway.", CORAL),
        ("RAG", VIOLET, ["Prompt", "Retrieve", "LLM", "Answer"],
         "Grounded in your documents. Still cannot look outside them, still cannot act.", AMBER),
        ("Agent", MINT, ["Goal", "Plan", "Tools ×N", "Act", "Result"],
         "Decides what it needs, fetches it, acts on it, and stops when done.", MINT),
    ]
    y = BODY_Y + Inches(0.3)
    for name, accent, stages, verdict, vcol in rows:
        label(s, M_L, y + Inches(0.28), Inches(1.5), name, color=accent,
              size=Pt(15), align=PP_ALIGN.LEFT, bold=True)
        x = M_L + Inches(1.6)
        bw = Inches(1.62)
        gap = Inches(0.42)
        for i, st in enumerate(stages):
            fill = PANEL_HI if st in ("LLM", "Tools ×N", "Plan") else PANEL
            diag_box(s, x, y, bw, Inches(0.82), st,
                     accent=accent if fill is PANEL_HI else STROKE_HI, fill=fill,
                     size=Pt(12))
            if i < len(stages) - 1:
                arrow(s, x + bw, y + Inches(0.41), x + bw + gap, y + Inches(0.41),
                      color=accent, pt=1.25)
            x += bw + gap
        _, tf = textbox(s, M_L + Inches(1.6), y + Inches(0.94),
                        W - M_R - M_L - Inches(1.6), Inches(0.34))
        write(tf, verdict, size=SZ_BODY_SM, color=vcol, space_after=0)
        y += Inches(1.36)

    rect(s, M_L, y + Inches(0.04), CONTENT_W, Inches(0.58), fill=BG_DEEP,
         line=CYAN_DEEP)
    _, tf = textbox(s, M_L + Inches(0.3), y + Inches(0.18), CONTENT_W - Inches(0.6),
                    Inches(0.4))
    write(tf, "Each row adds one thing. RAG adds knowledge. Agents add decisions — "
              "and consequences.",
          size=SZ_BODY, color=CYAN, bold=True, space_after=0)

    notes(s, """
THE SPINE OF THE SECTION (4 min). Draw these three rows on the board as you talk; the
slide is just the reference copy.

The question at the top is chosen deliberately — it needs live information (defeats
row 1), it is not in any internal document (defeats row 2), and "should we react"
implies doing something. Ask the room which row can answer it before you tell them.

The ⟲ on the agent row is the whole session. Flag it now, promise the loop slide.
""")


def s06_arch_llm(deck):
    s = deck.slide()
    title(s, "Architecture 1 — the model alone", eyebrow_text="LLM-only", accent=CYAN)
    subtitle(s, "What you have been building since week five.")

    xs, w = cols(2, gap=Inches(0.5))

    rect(s, xs[0], BODY_Y + Inches(0.34), w, Inches(3.7), fill=PANEL, line=STROKE)
    label(s, xs[0] + Inches(0.34), BODY_Y + Inches(0.62), w - Inches(0.68),
          "What it is good at", color=MINT, size=Pt(17), align=PP_ALIGN.LEFT, bold=True)
    bullets(s, xs[0] + Inches(0.36), BODY_Y + Inches(1.14), w - Inches(0.72),
            ["Anything that is pure language: rewrite, summarise, translate, classify.",
             "Reasoning over text you hand it inside the prompt.",
             "Generation where there is no single correct answer.",
             "One turn, predictable cost, predictable latency."], accent=MINT,
            size=SZ_BODY_SM, step=Inches(0.62))

    rect(s, xs[1], BODY_Y + Inches(0.34), w, Inches(3.7), fill=PANEL, line=STROKE)
    label(s, xs[1] + Inches(0.34), BODY_Y + Inches(0.62), w - Inches(0.68),
          "Three hard walls", color=CORAL, size=Pt(17), align=PP_ALIGN.LEFT, bold=True)
    y = BODY_Y + Inches(1.14)
    for k, v in [("Frozen", "Knows nothing after its training cutoff. Not 'a bit stale' — nothing."),
                 ("Sealed", "Cannot read your database, your repo, today's web. The prompt is the whole world."),
                 ("Inert", "Produces text. Cannot send, write, book, deploy or change anything.")]:
        _, tf = textbox(s, xs[1] + Inches(0.36), y, Inches(1.2), Inches(0.3))
        write(tf, k, size=SZ_BODY_SM, color=CORAL, bold=True, space_after=0)
        _, tf = textbox(s, xs[1] + Inches(1.62), y, w - Inches(2.0), Inches(0.9))
        write(tf, v, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
        y += Inches(0.92)

    _, tf = textbox(s, M_L, BODY_Y + Inches(4.3), CONTENT_W, Inches(0.4))
    write(tf, "And when it hits a wall it does not stop — it produces a fluent, "
              "confident, wrong answer. That is the behaviour the next two "
              "architectures exist to fix.",
          size=SZ_BODY, color=AMBER, space_after=0)

    notes(s, """
ARCH 1 (3 min). Keep the left column short — they know it. Spend the time on the
right.

Best live moment: ask the model something time-sensitive on screen right now and read
the answer out. Whatever it says is your material. If it refuses, that is the honest
version of the same wall.
""")


def s07_arch_rag(deck):
    s = deck.slide()
    title(s, "Architecture 2 — retrieval bolted on", eyebrow_text="RAG", accent=VIOLET)
    subtitle(s, "You solved wall one and wall two. Wall three is untouched.")

    y = BODY_Y + Inches(0.3)
    stages = [("Question", STROKE_HI), ("Embed", VIOLET), ("Vector search", VIOLET),
              ("Top-k chunks", VIOLET), ("LLM", PANEL_HI), ("Grounded answer", STROKE_HI)]
    bw = Inches(1.72)
    gap = Inches(0.28)
    x = M_L + Inches(0.3)
    for i, (st, accent) in enumerate(stages):
        diag_box(s, x, y, bw, Inches(0.8), st,
                 accent=VIOLET if accent is PANEL_HI else accent,
                 fill=PANEL_HI if accent is PANEL_HI else PANEL, size=Pt(11))
        if i < len(stages) - 1:
            arrow(s, x + bw, y + Inches(0.4), x + bw + gap, y + Inches(0.4),
                  color=VIOLET, pt=1.25)
        x += bw + gap

    xs, w = cols(3)
    cy = y + Inches(1.28)
    for cx, (lab, body, accent) in zip(xs, [
        ("What RAG fixed", ["Knowledge is no longer frozen — it is whatever is in the index.",
                            "Answers can cite. Hallucination drops sharply."], MINT),
        ("What RAG did not fix", ["Retrieval happens once, before the model thinks.",
                                  "You decided to retrieve. You decided from where."], AMBER),
        ("The tell", ["Ask a RAG system to actually do something and it writes you a "
                      "paragraph describing what should be done."], CORAL),
    ]):
        card(s, cx, cy, w, Inches(1.85), lab, body, accent=accent,
             body_size=SZ_BODY_SM, pad=Inches(0.26))

    band = rect(s, M_L, cy + Inches(2.1), CONTENT_W, Inches(0.78), fill=BG_DEEP,
                line=STROKE_HI)
    _, tf = textbox(s, M_L + Inches(0.3), cy + Inches(2.3), CONTENT_W - Inches(0.6),
                    Inches(0.5))
    write(tf, ["Hold this thought for section 02: in an agent, RAG does not disappear — "
               "it becomes one tool among several, called only when the agent decides "
               "it needs it."],
          size=SZ_BODY, color=VIOLET, space_after=0)

    notes(s, """
ARCH 2 (4 min). This is a callback, not new material — move briskly through the
pipeline and land on the middle card.

"Retrieval happens once, before the model thinks" is the sentence that motivates
everything after it. In RAG, *you* wrote the control flow: embed, search, stuff,
generate. The model never got a vote.

The closing band is important — students often think agents replace RAG. They don't.
RAG gets demoted from architecture to tool.
""")


def s08_arch_agent(deck):
    s = deck.slide()
    title(s, "Architecture 3 — the model gets a vote", eyebrow_text="Agent", accent=MINT)
    subtitle(s, "Same LLM. What changed is who writes the control flow.")

    bx = M_L + Inches(0.2)
    bw = Inches(2.05)
    y = BODY_Y + Inches(0.5)
    boxes = [("Goal", STROKE_HI, PANEL), ("LLM decides", MINT, PANEL_HI),
             ("Tool runs", VIOLET, PANEL), ("Result back", CYAN, PANEL)]
    gap = Inches(0.36)
    x = bx
    for i, (t, accent, fill) in enumerate(boxes):
        diag_box(s, x, y, bw, Inches(0.86), t, accent=accent, fill=fill, size=Pt(13))
        if i < len(boxes) - 1:
            arrow(s, x + bw, y + Inches(0.43), x + bw + gap, y + Inches(0.43),
                  color=MINT, pt=1.4)
        x += bw + gap
    last_x = x - gap - bw
    loop_arrow(s, bx + bw + gap, y, last_x + bw - bx - bw - gap, Inches(0.86),
               "until the goal is met, or the budget runs out",
               color=CORAL, drop=Inches(0.62))

    diag_box(s, x + Inches(0.06), y, Inches(1.75), Inches(0.86), "Done",
             accent=STROKE_HI, fill=PANEL, size=Pt(13))
    arrow(s, last_x + bw, y + Inches(0.43), x + Inches(0.06), y + Inches(0.43),
          color=STROKE_HI, pt=1.25)

    xs, w = cols(3)
    cy = y + Inches(2.15)
    for cx, (lab, body, accent) in zip(xs, [
        ("Knowledge", ["Fetched when needed, from wherever it lives — web, DB, repo, "
                       "your RAG index."], CYAN),
        ("Control flow", ["Written at runtime by the model, not at design time by you. "
                          "This is the actual change."], MINT),
        ("Output", ["A side effect in the world, not a paragraph about one. Files, "
                    "tickets, emails, PRs."], AMBER),
    ]):
        card(s, cx, cy, w, Inches(1.5), lab, body, accent=accent,
             body_size=SZ_BODY_SM, pad=Inches(0.26))

    notes(s, """
ARCH 3 (4 min). Walk the loop with your finger, twice. First pass: name each box.
Second pass: say what is different — the arrow from "Result back" to "LLM decides" is
the entire subject of the session.

Say explicitly: the LLM in box two is the *same model* as architecture one. Nobody
retrained anything. We wrapped it in a while loop and gave it functions to call. That
is genuinely all an agent is, and saying so early stops the mystification.

The red loop label matters: an agent without a budget is a bug with a credit card.
""")


def s09_arch_choose(deck):
    s = deck.slide()
    title(s, "Which one should you actually build?", eyebrow_text="The engineering call")

    y = table(s, M_L, BODY_Y + Inches(0.12), CONTENT_W,
              ["", "LLM-only", "RAG", "Agent"],
              [["Question it answers", "“Rewrite this”", "“What do our docs say?”", "“Get this done”"],
               ["Who writes control flow", "You", "You", "The model, at runtime"],
               ["Determinism", "Same in → same out (ish)", "Predictable pipeline", "Two runs, two paths"],
               ["Latency", "One call", "Two calls", "Five to fifty calls"],
               ["Cost per request", "Lowest", "Low", "10–100× higher"],
               ["Debuggability", "Read the prompt", "Read the chunks", "Read the whole trajectory"],
               ["Blast radius if wrong", "A bad sentence", "A bad citation", "A real action, already taken"]],
              col_ratios=[1.5, 1.25, 1.35, 1.6], row_h=Inches(0.5), accent=CYAN)

    band = rect(s, M_L, y + Inches(0.22), CONTENT_W, Inches(0.86), fill=BG_DEEP,
                line=CYAN_DEEP)
    _, tf = textbox(s, M_L + Inches(0.32), y + Inches(0.4), CONTENT_W - Inches(0.64),
                    Inches(0.56))
    write(tf, ["Default to the simplest row that solves the problem. Reach for an agent "
               "when the steps genuinely cannot be known in advance — not because agents "
               "are the interesting part of the syllabus."],
          size=SZ_BODY, color=CYAN, bold=True, space_after=0)

    notes(s, """
THE CALL (4 min). This is the slide senior engineers in the room will respect you for.

Two rows to dwell on. "Determinism": two runs of the same agent on the same input can
take different paths and both be correct — that breaks every testing instinct they
have, and section 07 is the answer. "Blast radius": a wrong answer is embarrassing, a
wrong action is an incident.

Ask for a show of hands on a current project and which row it belongs in. Usually at
least one person describes something that should be a RAG pipeline and is being built
as an agent.
""")


# ==================================================== 02 WHAT IS AN AGENT

def s10_div2(deck):
    s = divider(deck, "02", "Section two · 25 minutes", "What an agent actually is",
                "Strip the marketing away and there is a precise, useful definition "
                "underneath.", accent=CYAN)
    notes(s, """
TRANSITION. "Agent" now means anything with an LLM in it. For the next twenty-five
minutes we use exactly one definition and everything later in the day hangs off it.
""")


def s11_definition(deck):
    s = deck.slide()
    title(s, "An agent is software you give a goal, not instructions",
          eyebrow_text="Definition", accent=CYAN)

    xs, w = cols(2, gap=Inches(0.5))

    rect(s, xs[0], BODY_Y, w, Inches(3.9), fill=PANEL, line=STROKE)
    _, tf = textbox(s, xs[0] + Inches(0.34), BODY_Y + Inches(0.32), w - Inches(0.68), Inches(3.3))
    write(tf, [
        ("The working definition", {"size": SZ_LABEL, "bold": True, "color": CYAN,
                                    "space_after": Pt(10)}),
        ("A system that pursues a goal on your behalf — deciding for itself what steps "
         "to take, which tools to call, and when it is done.",
         {"size": Pt(18), "color": TEXT, "space_after": Pt(16), "line_spacing": 1.25}),
        ("Traditional software follows rules you wrote. An agent makes decisions you "
         "did not enumerate. That single difference is the whole subject.",
         {"size": SZ_BODY, "color": TEXT_DIM, "space_after": Pt(0)}),
    ])

    y = BODY_Y
    for lab, body in [
        ("Powered by an LLM, but not equal to one",
         "The model supplies judgement. The agent supplies loop, tools and state."),
        ("Non-deterministic by design",
         "The same goal can be reached two different ways. Plan for that, don't fight it."),
        ("Bounded by what you let it touch",
         "Autonomy is a dial you set, not a property the model has."),
    ]:
        card(s, xs[1], y, w, Inches(1.22), lab, body, accent=CYAN,
             body_size=SZ_BODY, pad=Inches(0.26))
        y += Inches(1.34)

    notes(s, """
CORE (3 min). Land the definition word for word — it is referenced on a dozen later
slides and both notebooks.

The line that usually clicks: "you stop writing the steps and start writing the
success criteria." Give the room a beat to sit with that, because the
non-determinism card is the thing engineers push back on hardest — and rightly.
""")


def s12_goals(deck):
    s = deck.slide()
    title(s, "Instructions vs goals", eyebrow_text="The key difference")

    xs, w = cols(2, gap=Inches(0.5))

    rect(s, xs[0], BODY_Y, w, Inches(4.05), fill=PANEL, line=STROKE)
    label(s, xs[0] + Inches(0.32), BODY_Y + Inches(0.28), w - Inches(0.64),
          "You write the steps", color=CORAL, size=Pt(18), align=PP_ALIGN.LEFT, bold=True)
    steps = ["Check John's calendar for Tuesday",
             "Check whether 3pm is free",
             "Send a calendar invite to John",
             "Attach a video link",
             "Set the duration to one hour",
             "Add a reminder 15 minutes before"]
    y = BODY_Y + Inches(0.86)
    for i, st in enumerate(steps, 1):
        _, tf = textbox(s, xs[0] + Inches(0.34), y, Inches(0.34), Inches(0.28))
        write(tf, f"{i:02d}", size=SZ_BODY_SM, color=TEXT_MUTE, font=FONT_MONO, space_after=0)
        _, tf = textbox(s, xs[0] + Inches(0.82), y - Inches(0.02), w - Inches(1.2), Inches(0.34))
        write(tf, st, size=SZ_BODY, color=TEXT_DIM, space_after=0)
        y += Inches(0.44)
    _, tf = textbox(s, xs[0] + Inches(0.32), BODY_Y + Inches(3.55), w - Inches(0.64), Inches(0.3))
    write(tf, "Miss a step and it breaks. Change the requirement and you rewrite it.",
          size=SZ_BODY_SM, color=TEXT_MUTE, italic=True, space_after=0)

    rect(s, xs[1], BODY_Y, w, Inches(4.05), fill=PANEL_HI, line=STROKE_HI)
    label(s, xs[1] + Inches(0.32), BODY_Y + Inches(0.28), w - Inches(0.64),
          "You write the outcome", color=MINT, size=Pt(18), align=PP_ALIGN.LEFT, bold=True)

    rect(s, xs[1] + Inches(0.32), BODY_Y + Inches(0.86), w - Inches(0.64),
         Inches(0.86), fill=BG_DEEP, line=CYAN_DEEP)
    _, tf = textbox(s, xs[1] + Inches(0.56), BODY_Y + Inches(1.06), w - Inches(1.12), Inches(0.6))
    write(tf, "“Book time with John whenever we're both free this month.”",
          size=SZ_BODY, color=CYAN, italic=True, space_after=0)

    label(s, xs[1] + Inches(0.32), BODY_Y + Inches(1.94), w - Inches(0.64),
          "The agent works out the rest", color=TEXT_MUTE, size=SZ_LABEL,
          align=PP_ALIGN.LEFT, bold=True)
    bullets(s, xs[1] + Inches(0.38), BODY_Y + Inches(2.34), w - Inches(0.76),
            ["Read both calendars", "Find genuine mutual availability",
             "Infer a sensible duration", "Send the invite, fully formed"],
            accent=MINT, step=Inches(0.4))

    notes(s, """
CONTRAST (3 min). Read the left column out loud, all six steps, deliberately slowly.
The tedium is the argument.

Then the right. The point is not that the agent is smarter — it is that the
specification got shorter and more durable. When the requirement changes to "and make
it an afternoon", the left column is a rewrite and the right column is six words.

Push back on yourself here so they don't have to: the left column always works. The
right column mostly works. That trade is the real decision.
""")


def s13_llm_vs_agent(deck):
    s = deck.slide()
    title(s, "Language model vs agent", eyebrow_text="Not the same thing")

    label_w = Inches(2.05)
    col_w = int((CONTENT_W - label_w - Inches(0.24)) / 2)
    x_llm = M_L + label_w + Inches(0.12)
    x_ag = x_llm + col_w + Inches(0.12)

    for x, txt, colr in [(x_llm, "Language model", TEXT_DIM), (x_ag, "Agent", CYAN)]:
        label(s, x + Inches(0.24), BODY_Y - Inches(0.06), col_w - Inches(0.4),
              txt.upper(), color=colr, size=SZ_LABEL, align=PP_ALIGN.LEFT, bold=True)

    rows = [
        ("Knowledge", "Frozen at the training cutoff", "Pulls live information when it needs it"),
        ("Interface", "Text in → text out", "Goal in → actions out"),
        ("Reach", "Cannot touch anything outside the prompt", "Browses, queries databases, calls your APIs"),
        ("When unsure", "Fills the gap with a plausible guess", "Goes and looks it up, then cites it"),
        ("Control flow", "One turn, then it stops", "Loops until the goal is met or a budget runs out"),
        ("In the wild", "Raw ChatGPT, a bare API call", "Claude Code, Cursor agent mode, n8n AI Agent node"),
    ]
    y = BODY_Y + Inches(0.34)
    h = Inches(0.62)
    for lab, a, b in rows:
        _, tf = textbox(s, M_L, y + Inches(0.16), label_w, Inches(0.34))
        write(tf, lab, size=SZ_BODY, color=TEXT, bold=True, space_after=0)
        rect(s, x_llm, y, col_w, h, fill=PANEL, line=STROKE)
        _, tf = textbox(s, x_llm + Inches(0.24), y + Inches(0.17), col_w - Inches(0.48), Inches(0.36))
        write(tf, a, size=SZ_BODY_SM, color=TEXT_MUTE, space_after=0)
        rect(s, x_ag, y, col_w, h, fill=PANEL_HI, line=STROKE_HI)
        _, tf = textbox(s, x_ag + Inches(0.24), y + Inches(0.17), col_w - Inches(0.48), Inches(0.36))
        write(tf, b, size=SZ_BODY_SM, color=TEXT, space_after=0)
        y += h + Inches(0.08)

    _, tf = textbox(s, M_L, y + Inches(0.06), CONTENT_W, Inches(0.34))
    write(tf, "Models predict text. Agents take actions — and have to live with them.",
          size=SZ_BODY, color=CYAN, bold=True, space_after=0)

    notes(s, """
TABLE (3 min). Don't read every row. Take "when unsure" and "control flow" — those two
are where the engineering lives.

"Loops until the goal is met or a budget runs out" is worth pausing on: the budget is
your job. No budget is how people wake up to a four-hundred-dollar bill from a run
that got stuck calling the same search three hundred times.
""")


def s14_not_an_agent(deck):
    s = deck.slide()
    title(s, "Four things people call agents that aren't",
          eyebrow_text="Calibration", accent=CORAL)
    subtitle(s, "Run the definition against each one. Something is always missing.")

    xs, w = cols(4, gap=Inches(0.28))
    items = [
        ("A chatbot", "Even a very good one.", "No tools, no loop, no action. It "
         "produces text and stops.", "Missing: tools, execution"),
        ("A prompt chain", "Step 1 feeds step 2 feeds step 3.", "You wrote the order. "
         "The model never chose anything.", "Missing: planning"),
        ("A Zapier / n8n flow", "Triggers and actions on a fixed wire.", "Real "
         "execution, zero decisions. It runs the same path every time.", "Missing: planning"),
        ("RAG over your docs", "Retrieval plus generation.", "Knowledge without agency. "
         "It cannot change anything in the world.", "Missing: execution"),
    ]
    y = BODY_Y + Inches(0.48)
    for x, (name, sub, why, missing) in zip(xs, items):
        rect(s, x, y, w, Inches(3.05), fill=PANEL, line=STROKE)
        _, tf = textbox(s, x + Inches(0.26), y + Inches(0.28), w - Inches(0.52), Inches(0.36))
        write(tf, name, size=Pt(17), color=TEXT, bold=True, space_after=0)
        _, tf = textbox(s, x + Inches(0.26), y + Inches(0.72), w - Inches(0.52), Inches(0.4))
        write(tf, sub, size=Pt(11), color=TEXT_MUTE, italic=True, space_after=0)
        _, tf = textbox(s, x + Inches(0.26), y + Inches(1.26), w - Inches(0.52), Inches(1.2))
        write(tf, why, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
        pill(s, x + Inches(0.26), y + Inches(2.4), w - Inches(0.52), Inches(0.36),
             missing, fill=BG_DEEP, line=CORAL, color=CORAL, size=Pt(10), bold=True)

    _, tf = textbox(s, M_L, y + Inches(3.32), CONTENT_W, Inches(0.4))
    write(tf, "None of these are bad. Three of the four are the right answer far more "
              "often than an agent is. They just aren't agents.",
          size=SZ_BODY, color=TEXT_MUTE, italic=True, space_after=0)

    notes(s, """
CALIBRATION (3 min). This is the slide that stops the definition being abstract.

The n8n card is deliberate — you are about to demo n8n, and you want them to
understand that a plain n8n *workflow* is not an agent, while the AI Agent node inside
n8n is. That distinction is the whole point of the demo.

Closing line matters: do not let them leave thinking chatbots and pipelines are
failures. They are usually the correct engineering choice.
""")


def s15_four_pillars(deck):
    s = deck.slide()
    title(s, "Four capabilities make something an agent", eyebrow_text="The test")
    subtitle(s, "Miss any one of these and you have a chatbot with extra steps.")

    xs, w = cols(4, gap=Inches(0.28))
    items = [
        ("01", "Planning", CYAN,
         "Turns a goal into an ordered set of tasks — without you supplying the order."),
        ("02", "Tools", VIOLET,
         "Reaches outside itself: APIs, databases, the web, your file system."),
        ("03", "Memory", MINT,
         "Holds context across steps and carries knowledge in from outside."),
        ("04", "Action", AMBER,
         "Actually does the thing. Writes the file, sends the mail, opens the PR."),
    ]
    y = BODY_Y + Inches(0.52)
    for x, (num, name, accent, body) in zip(xs, items):
        rect(s, x, y, w, Inches(2.85), fill=PANEL, line=STROKE)
        _, tf = textbox(s, x + Inches(0.28), y + Inches(0.3), w - Inches(0.56), Inches(0.5))
        write(tf, num, size=Pt(28), color=accent, bold=True, space_after=0, line_spacing=1.0)
        _, tf = textbox(s, x + Inches(0.28), y + Inches(0.92), w - Inches(0.56), Inches(0.36))
        write(tf, name, size=Pt(19), color=TEXT, bold=True, space_after=0)
        _, tf = textbox(s, x + Inches(0.28), y + Inches(1.42), w - Inches(0.56), Inches(1.2))
        write(tf, body, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)

    _, tf = textbox(s, M_L, y + Inches(3.1), CONTENT_W, Inches(0.4))
    write(tf, "These four are the checklist for the rest of the day — and the four "
              "things every framework in weeks 11 to 13 gives you a class for.",
          size=SZ_BODY, color=CYAN, space_after=0)

    notes(s, """
FRAMEWORK (3 min). This is the spine of section 03 and the checklist for auditing
anything that calls itself an agent.

Run the test live on the previous slide's four impostors. Then run it on something
they use daily — Cursor has all four; a Zapier zap has action and nothing else.

Tell them these four map one-to-one onto n8n's AI Agent node, which they are about to
see: Chat Model, Tool, Memory, and the loop that does the acting.
""")


def s16_agent_loop(deck):
    s = deck.slide()
    title(s, "Underneath all four: one loop", eyebrow_text="The mechanism", accent=MINT)
    subtitle(s, "Thought → Action → Observation, repeated until a stopping condition fires.")
    badge(s, W - M_R - Inches(1.35), Inches(0.66), "the core idea", color=MINT)

    y = BODY_Y + Inches(0.62)
    bw = Inches(2.3)
    h = Inches(0.92)
    gap = Inches(0.5)
    x0 = M_L + Inches(0.55)
    stages = [
        ("THOUGHT", "What do I need\nnext?", CYAN),
        ("ACTION", "Call tool X\nwith args Y", VIOLET),
        ("OBSERVATION", "Tool result\ncomes back", MINT),
    ]
    x = x0
    for i, (name, body, accent) in enumerate(stages):
        rect(s, x, y, bw, h, fill=PANEL_HI, line=accent, line_pt=1.4)
        label(s, x + Inches(0.16), y + Inches(0.16), bw - Inches(0.32), name,
              color=accent, size=Pt(10), bold=True)
        _, tf = textbox(s, x + Inches(0.16), y + Inches(0.44), bw - Inches(0.32), Inches(0.5))
        write(tf, body.split("\n"), size=Pt(11), color=TEXT_DIM,
              align=PP_ALIGN.CENTER, space_after=0)
        if i < 2:
            arrow(s, x + bw, y + h // 2, x + bw + gap, y + h // 2, color=MINT, pt=1.5)
        x += bw + gap

    loop_arrow(s, x0, y, (bw * 3 + gap * 2), h, "repeat", color=CORAL,
               drop=Inches(0.62))

    stop_x = x + Inches(0.18)
    diag_box(s, stop_x, y, Inches(2.0), h, "STOP\nfinal answer", accent=AMBER,
             fill=PANEL, size=Pt(12))
    arrow(s, x0 + bw * 3 + gap * 2, y + h // 2, stop_x, y + h // 2,
          color=AMBER, pt=1.4)

    cy = y + Inches(2.05)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], cy, w, Inches(2.62), [
        "while True:",
        "    reply = llm(msgs, tools=TOOLS)   # thought",
        "    if not reply.tool_calls:",
        "        return reply.content         # stop",
        "    for call in reply.tool_calls:    # action",
        "        out = dispatch(call)",
        "        msgs.append(tool_msg(out))   # observation",
        "    steps += 1",
        "    if steps > MAX: raise Budget()",
    ], size=Pt(10))

    label(s, xs[1] + Inches(0.04), cy - Inches(0.02), w, "WHAT TO NOTICE",
          color=TEXT_MUTE, size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    bullets(s, xs[1] + Inches(0.04), cy + Inches(0.34), w - Inches(0.1), [
        "The model never runs anything. It asks; your code executes.",
        "The stop condition is “no tool call requested” — the model decides it is done.",
        "MAX_STEPS is not optional. It is the only thing between you and an infinite loop.",
        "Every framework in weeks 11–13 is this loop plus ergonomics.",
    ], accent=MINT, size=SZ_BODY_SM, step=Inches(0.56))

    notes(s, """
THE MECHANISM (5 min) — NEW, and the most important slide before the notebook.

Draw the loop on the board first, then reveal this. Three boxes and a back-edge.

Say the ReAct name once (Yao et al., 2022) and move on — the pattern matters, the
paper does not.

The single most common misconception in the room: that the LLM "calls" the function.
It does not. It emits a JSON blob that *names* a function and its arguments. Your code
reads that blob and calls the function. Hammer this — the tool-schema slide in
section 03 and the whole of tomorrow's MCP session depend on it.

Point at MAX_STEPS and tell them we will watch it save us in the notebook.
""")


def s17_composite(deck):
    s = deck.slide()
    title(s, "All four at once: “onboard our new developer”",
          eyebrow_text="Putting it together", accent=VIOLET)

    xs, w = cols(4, gap=Inches(0.28))
    steps = [
        ("Planning", CYAN, "Writes the onboarding checklist itself — accounts, access, "
                           "reading, first task, week-one check-in."),
        ("Tools", VIOLET, "Reaches HR for the start date, GitHub for team repos, Slack "
                          "for channels, Calendar for the intro calls."),
        ("Memory", MINT, "Pulls your existing onboarding template so the new hire gets "
                         "your process, not a generic one."),
        ("Action", AMBER, "Creates the accounts, sends the welcome mail, books the "
                          "meetings, opens a tracking issue."),
    ]
    y = BODY_Y + Inches(0.32)
    for i, (x, (name, accent, body)) in enumerate(zip(xs, steps)):
        rect(s, x, y, w, Inches(2.6), fill=PANEL, line=STROKE)
        b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, Pt(3))
        _fill(b, accent)
        _line(b, None)
        b.shadow.inherit = False
        _, tf = textbox(s, x + Inches(0.26), y + Inches(0.34), w - Inches(0.52), Inches(0.34))
        write(tf, name, size=Pt(17), color=accent, bold=True, space_after=0)
        _, tf = textbox(s, x + Inches(0.26), y + Inches(0.86), w - Inches(0.52), Inches(1.5))
        write(tf, body, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
        if i < 3:
            cx = x + w + Inches(0.02)
            arrow(s, cx, y + Inches(1.3), cx + Inches(0.24), y + Inches(1.3),
                  color=STROKE_HI, pt=1.25)

    rect(s, M_L, y + Inches(2.86), CONTENT_W, Inches(0.72), fill=BG_DEEP, line=CYAN_DEEP)
    _, tf = textbox(s, M_L + Inches(0.3), y + Inches(3.06), CONTENT_W - Inches(0.6),
                    Inches(0.4))
    write(tf, "One sentence in. Four capabilities firing. And exactly one place you "
              "want a human: before the accounts are actually created.",
          size=SZ_BODY, color=CYAN, space_after=0)

    notes(s, """
SYNTHESIS (3 min). Walk it left to right once, quickly.

Then ask the room where they would put the human gate. Most say "before account
creation", which is the right instinct, and it hands you section 07 for free.

Transition into section 03: we have named the four pillars; now we open each one.
""")


# ========================================================= 03 ANATOMY

def s18_div3(deck):
    s = divider(deck, "03", "Section three · 30 minutes", "Anatomy of an agent",
                "Four pillars, one at a time — and what breaks inside each one.",
                accent=VIOLET)
    notes(s, """
TRANSITION. We have the definition and the loop. Now open the box: what are the parts,
how do you build each one, and what goes wrong.
""")


def s19_brain(deck):
    s = deck.slide()
    title(s, "The model is the brain — and only the brain",
          eyebrow_text="Anatomy", accent=VIOLET)

    y = BODY_Y + Inches(0.5)
    box_w = Inches(2.6)
    gap = Inches(0.52)
    parts = [
        ("Model", "Judgement, language,\nreasoning", VIOLET),
        ("Tools", "Reach into systems\nyou care about", CYAN),
        ("Loop + state", "Memory, retries,\nstopping conditions", MINT),
    ]
    x = M_L + Inches(0.25)
    for i, (name, body, accent) in enumerate(parts):
        rect(s, x, y, box_w, Inches(1.7), fill=PANEL, line=accent, line_pt=1.25)
        _, tf = textbox(s, x + Inches(0.26), y + Inches(0.3), box_w - Inches(0.52), Inches(0.36))
        write(tf, name, size=Pt(19), color=accent, bold=True, space_after=0)
        _, tf = textbox(s, x + Inches(0.26), y + Inches(0.82), box_w - Inches(0.52), Inches(0.7))
        write(tf, body.split("\n"), size=SZ_BODY_SM, color=TEXT_DIM, space_after=Pt(1))
        if i < 2:
            label(s, x + box_w + Inches(0.14), y + Inches(0.68), gap - Inches(0.28),
                  "+", color=TEXT_MUTE, size=Pt(24), bold=True, h=Inches(0.4))
        x += box_w + gap

    eq_x = x + Inches(0.08)
    label(s, eq_x - Inches(0.5), y + Inches(0.68), Inches(0.5), "=", color=TEXT_MUTE,
          size=Pt(24), bold=True, h=Inches(0.4))
    rect(s, eq_x, y, Inches(1.85), Inches(1.7), fill=PANEL_HI, line=STROKE_HI)
    label(s, eq_x + Inches(0.24), y + Inches(0.62), Inches(1.4), "An agent",
          color=TEXT, size=Pt(19), bold=True, h=Inches(0.6))

    _, tf = textbox(s, M_L, BODY_Y + Inches(2.72), CONTENT_W, Inches(1.4))
    write(tf, [
        ("Swap the model and everything downstream changes — how good the plan is, how "
         "often a tool call is malformed, how much the run costs, how long you wait.",
         {"size": SZ_BODY, "color": TEXT_DIM, "space_after": Pt(10)}),
        ("It is the highest-leverage decision in the system and the easiest one to "
         "revisit. Put the model id in config on day one — every team that hard-codes "
         "it regrets it within a month.",
         {"size": SZ_BODY, "color": TEXT_MUTE}),
    ])

    notes(s, """
ANATOMY (2 min). The equation is the takeaway. People say "agent" when they mean
"model", then wonder why swapping GPT for Claude did not fix their broken loop.

Practical instruction they can use today: model id in config, never in code.
""")


def s20_planning_outside(deck):
    s = deck.slide()
    title(s, "Planning, watched from the outside", eyebrow_text="Capability 01", accent=CYAN)

    rect(s, M_L, BODY_Y, Inches(3.55), Inches(1.15), fill=BG_DEEP, line=CYAN_DEEP)
    label(s, M_L + Inches(0.26), BODY_Y + Inches(0.22), Inches(3.05), "YOU SAY",
          color=TEXT_MUTE, size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    _, tf = textbox(s, M_L + Inches(0.26), BODY_Y + Inches(0.55), Inches(3.05), Inches(0.42))
    write(tf, "“Research our competitors.”", size=SZ_SUB, color=CYAN, italic=True,
          space_after=0)

    _, tf = textbox(s, M_L, BODY_Y + Inches(1.6), Inches(3.55), Inches(2.4))
    write(tf, [
        ("Three words in.", {"size": SZ_BODY, "color": TEXT, "bold": True,
                             "space_after": Pt(8)}),
        ("Nobody told it to look at pricing. Nobody told it to read reviews. It "
         "decomposed the goal, chose an order, and set its own stopping condition.",
         {"size": SZ_BODY_SM, "color": TEXT_DIM, "space_after": Pt(10)}),
        ("This is the capability people underestimate — and the one that makes agents "
         "hard to test.", {"size": SZ_BODY_SM, "color": TEXT_MUTE}),
    ])

    x = M_L + Inches(4.15)
    w = W - M_R - x
    label(s, x, BODY_Y - Inches(0.06), w, "THE PLAN IT WROTE ITSELF", color=TEXT_MUTE,
          size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)

    plan = ["Identify who the real competitors are",
            "Pull and read their product surface",
            "Compare pricing and packaging",
            "Mine customer reviews for weak points",
            "Synthesise into a one-page summary"]
    y = BODY_Y + Inches(0.34)
    for i, step in enumerate(plan, 1):
        rect(s, x, y, w, Inches(0.66), fill=PANEL, line=STROKE)
        n = s.shapes.add_shape(MSO_SHAPE.OVAL, x + Inches(0.22), y + Inches(0.17),
                               Inches(0.32), Inches(0.32))
        _fill(n, CYAN_DEEP)
        _line(n, CYAN)
        n.shadow.inherit = False
        tf = n.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        write(tf, str(i), size=Pt(11), color=TEXT, bold=True, align=PP_ALIGN.CENTER,
              space_after=0)
        _, tf = textbox(s, x + Inches(0.72), y + Inches(0.2), w - Inches(1.0), Inches(0.34))
        write(tf, step, size=SZ_BODY, color=TEXT_DIM, space_after=0)
        if i < len(plan):
            arrow(s, x + Inches(0.38), y + Inches(0.66), x + Inches(0.38),
                  y + Inches(0.74), color=STROKE_HI, pt=1)
        y += Inches(0.74)

    notes(s, """
CAPABILITY 01 (3 min). Say the prompt out loud — three words — then let the plan land.

The honest caveat belongs here, not later: a self-written plan is also a
self-justified plan. If step two is wrong, steps three to five are confidently wrong
too. That is exactly why LLM-as-judge and critic agents exist, and why section 07 is
on the agenda at all.
""")


def s21_planning_deep(deck):
    s = _pillar_slide(
        deck, "01", "Planning", CYAN,
        "How a goal becomes an ordered list of tasks, without you writing the list.",
        [("Decompose", ["Break the goal into tasks small enough to have an obvious "
                        "success test.",
                        "“Improve API performance” becomes five things you can "
                        "actually check."]),
         ("Sequence", ["Work out what depends on what.",
                       "Profiling has to happen before optimising, and the agent has "
                       "to notice that on its own."]),
         ("Re-plan", ["A plan that survives contact with reality is rare.",
                      "Good agents revise mid-run when a step returns something "
                      "unexpected."])],
        "Chain-of-thought prompting made this explicit. Agent frameworks made it "
        "automatic — which is convenient right up until the plan is wrong and nothing "
        "in the system disagrees with it.")
    notes(s, """
PILLAR 01 (2 min). Re-plan is the card that separates a real agent from a script with
an LLM in it. If it cannot change its mind after a tool returns something surprising,
it will fail the first time the world does not match its assumption.

Note for later: in Week 13 LangGraph makes re-planning an explicit edge in a graph.
Today it is implicit — it happens because the loop runs again with new observations in
the context.
""")


def s22_tools_deep(deck):
    s = _pillar_slide(
        deck, "02", "Tool use", VIOLET,
        "Everything the model cannot know or cannot do, delegated to something that can.",
        [("What a tool is", ["A function with a name, a description and a typed "
                             "signature.",
                             "The description is prompt engineering — the model picks "
                             "tools by reading it."]),
         ("How it goes wrong", ["Wrong tool for the job. Malformed arguments. "
                                "Calling the same tool in a loop.",
                                "Almost always a vague description, not a weak model."]),
         ("Designing them well", ["Few tools, sharply named. One job each.",
                                  "Return structured output and useful errors — the "
                                  "agent reads your error message."])],
        "The single highest-return thing you can do to a flaky agent is rewrite its "
        "tool descriptions. Treat them as part of the prompt, because that is exactly "
        "what they are.")
    notes(s, """
PILLAR 02 (2 min). Tell the debugging story: an agent that called search three times in
a row because the description said "search for information" instead of "search the web
for pages published in the last 30 days; returns titles, URLs and snippets".

Ask who in the room has written a tool description longer than one line. That is the
homework, and we prove it in section 06.
""")


def s23_tool_schema(deck):
    s = deck.slide()
    title(s, "A tool is a JSON schema and a round trip",
          eyebrow_text="Capability 02 · the mechanism", accent=VIOLET)
    badge(s, W - M_R - Inches(1.24), Inches(0.66), "read twice", color=VIOLET)

    xs, w = cols(2, gap=Inches(0.44))

    label(s, xs[0], BODY_Y - Inches(0.02), w, "WHAT YOU HAND THE MODEL",
          color=TEXT_MUTE, size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    code_block(s, xs[0], BODY_Y + Inches(0.3), w, Inches(2.72), [
        "{",
        '  "type": "function",',
        '  "function": {',
        '    "name": "web_search",',
        '    "description": "Search the live web.',
        '       Use for facts after your training',
        '       cutoff. Returns title, url, snippet.",',
        '    "parameters": {',
        '      "type": "object",',
        '      "properties": {"query": {"type":"string"}},',
        '      "required": ["query"]}}}',
    ], size=Pt(10))

    label(s, xs[0], BODY_Y + Inches(3.16), w, "WHAT COMES BACK", color=TEXT_MUTE,
          size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    code_block(s, xs[0], BODY_Y + Inches(3.46), w, Inches(1.16), [
        'tool_calls: [{ id: "call_a1",',
        '  name: "web_search",',
        '  arguments: {"query": "..."} }]',
    ], size=Pt(10.5))

    label(s, xs[1], BODY_Y - Inches(0.02), w, "THE ROUND TRIP", color=TEXT_MUTE,
          size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    steps = [
        ("1", "You send", "messages + the tool schemas, every single turn", CYAN),
        ("2", "Model replies", "not with an answer — with a request to call web_search", VIOLET),
        ("3", "Your code runs it", "the model has no network, no shell, no hands", AMBER),
        ("4", "You append", "the result as a tool message and call the model again", MINT),
    ]
    y = BODY_Y + Inches(0.3)
    for num, head, body, accent in steps:
        rect(s, xs[1], y, w, Inches(0.86), fill=PANEL, line=STROKE)
        n = s.shapes.add_shape(MSO_SHAPE.OVAL, xs[1] + Inches(0.24), y + Inches(0.27),
                               Inches(0.34), Inches(0.34))
        _fill(n, PANEL_HI)
        _line(n, accent)
        n.shadow.inherit = False
        tf = n.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        write(tf, num, size=Pt(11), color=accent, bold=True, align=PP_ALIGN.CENTER,
              space_after=0)
        _, tf = textbox(s, xs[1] + Inches(0.76), y + Inches(0.16), w - Inches(1.0), Inches(0.3))
        write(tf, head, size=SZ_BODY_SM, color=accent, bold=True, space_after=0)
        _, tf = textbox(s, xs[1] + Inches(0.76), y + Inches(0.46), w - Inches(1.0), Inches(0.32))
        write(tf, body, size=Pt(11), color=TEXT_DIM, space_after=0)
        y += Inches(0.96)

    rect(s, xs[1], y + Inches(0.06), w, Inches(0.78), fill=BG_DEEP, line=VIOLET)
    _, tf = textbox(s, xs[1] + Inches(0.26), y + Inches(0.24), w - Inches(0.52), Inches(0.5))
    write(tf, "The model never executes. It only ever asks.",
          size=SZ_BODY, color=VIOLET, bold=True, space_after=0)

    notes(s, """
THE MECHANISM (5 min) — NEW, and tomorrow's session is unreadable without it.

Read the description field out loud and make the point: this string is sent to the
model on every turn. It is prompt text with a JSON wrapper. A vague description is a
vague prompt.

Step 3 is where the penny drops for most people. The model is a text predictor sitting
in a data centre. It has no network access, no shell, no filesystem. When it "calls a
tool" it emits a structured string, and *you* — your ordinary Python — do the actual
work.

Now plant tomorrow: every team writes these schemas by hand, once per tool, per app,
per framework. MCP is the protocol that stops that. Do not explain more; just plant it.
""")


def s24_tools_reach(deck):
    s = deck.slide()
    title(s, "What it can reach, what it can do", eyebrow_text="Capabilities 02 and 04",
          accent=VIOLET)
    subtitle(s, "Reaching outside the model, then acting on what comes back.")

    xs, w = cols(2, gap=Inches(0.5))
    for x, (head, accent, items, foot) in zip(xs, [
        ("What it can reach", VIOLET,
         [("Web", "Live pages, search, anything with a URL"),
          ("Databases", "Your data, queried at the moment of the question"),
          ("APIs", "Third-party services, internal endpoints"),
          ("Files", "Read a repo, write a report, move things around"),
          ("Other agents", "Hand work off and take work back")],
         "Every tool is a new surface. Every surface is a new failure mode."),
        ("What it can do", AMBER,
         [("Write", "Code, documents, reports, migrations"),
          ("Send", "Email, Slack, tickets, notifications"),
          ("Change", "Open a PR, update a record, trigger a deploy"),
          ("Operate", "Drive other software on your behalf"),
          ("Delegate", "Spawn a sub-agent for a sub-goal")],
         "The step from suggesting to doing is where consequences begin."),
    ]):
        rect(s, x, BODY_Y + Inches(0.34), w, Inches(3.9), fill=PANEL, line=STROKE)
        label(s, x + Inches(0.32), BODY_Y + Inches(0.6), w - Inches(0.64), head,
              color=accent, size=Pt(18), align=PP_ALIGN.LEFT, bold=True)
        y = BODY_Y + Inches(1.16)
        for k, v in items:
            _, tf = textbox(s, x + Inches(0.32), y, Inches(1.35), Inches(0.3))
            write(tf, k, size=SZ_BODY_SM, color=TEXT, bold=True, space_after=0)
            _, tf = textbox(s, x + Inches(1.72), y, w - Inches(2.1), Inches(0.3))
            write(tf, v, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
            y += Inches(0.48)
        _, tf = textbox(s, x + Inches(0.32), BODY_Y + Inches(3.62), w - Inches(0.64), Inches(0.34))
        write(tf, foot, size=SZ_BODY_SM, color=TEXT_MUTE, italic=True, space_after=0)

    notes(s, """
CAPABILITIES 02 + 04 (3 min). Merged on purpose — tools without execution is just
retrieval, and execution without tools is just text.

The right-hand footer is the sentence to say slowly. Everything in section 07 follows
from it.
""")


def s25_memory_deep(deck):
    s = _pillar_slide(
        deck, "03", "Memory and knowledge", MINT,
        "What the agent carries between steps, and what it reaches for from outside.",
        [("Short-term", ["The current run: what has been tried, what came back, what "
                         "is left.",
                         "Lives in the context window, and the context window is "
                         "finite."]),
         ("Long-term", ["What survives past this run — prior conversations, decisions, "
                        "preferences.",
                        "Usually a vector store or a plain database. Boring is fine."]),
         ("External knowledge", ["Your docs, your schema, your runbooks — retrieved at "
                                 "the moment they are needed.",
                                 "This is where your RAG pipeline from week eight "
                                 "reappears, as a tool."])],
        "Most “the agent got dumber halfway through” complaints are a context problem, "
        "not a model problem. Watch what you are putting in the window, and prune it.")
    notes(s, """
PILLAR 03 (2 min). The third card is the callback they should be waiting for — RAG
does not die, it becomes `search_knowledge_base()` in the tool list.

The footer sets up section 06. Long runs degrade because the window fills with tool
output nobody needs any more.
""")


def s26_memory_taxonomy(deck):
    s = deck.slide()
    title(s, "Four kinds of memory, one context window",
          eyebrow_text="Capability 03 · the mechanism", accent=MINT)

    xs, w = cols(4, gap=Inches(0.26))
    kinds = [
        ("Working", MINT, "The message list this run",
         ["system prompt", "user goal", "every tool call + result"],
         "Free. Fills fast."),
        ("Episodic", CYAN, "What happened before",
         ["past conversations", "previous runs", "decisions taken"],
         "DB or vector store."),
        ("Semantic", VIOLET, "Facts about the world",
         ["your docs, schemas", "runbooks, policies", "product knowledge"],
         "This is RAG."),
        ("Procedural", AMBER, "How to do things here",
         ["system prompt itself", "few-shot examples", "tool descriptions"],
         "Mostly hand-written."),
    ]
    y = BODY_Y + Inches(0.4)
    for x, (name, accent, sub, items, foot) in zip(xs, kinds):
        rect(s, x, y, w, Inches(2.6), fill=PANEL, line=STROKE)
        b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, Pt(3))
        _fill(b, accent)
        _line(b, None)
        b.shadow.inherit = False
        _, tf = textbox(s, x + Inches(0.24), y + Inches(0.28), w - Inches(0.48), Inches(0.32))
        write(tf, name, size=Pt(16), color=accent, bold=True, space_after=0)
        _, tf = textbox(s, x + Inches(0.24), y + Inches(0.64), w - Inches(0.48), Inches(0.34))
        write(tf, sub, size=Pt(11), color=TEXT, space_after=0)
        _, tf = textbox(s, x + Inches(0.24), y + Inches(1.12), w - Inches(0.48), Inches(0.95))
        write(tf, [f"· {i}" for i in items], size=Pt(10.5), color=TEXT_DIM,
              space_after=Pt(3))
        _, tf = textbox(s, x + Inches(0.24), y + Inches(2.14), w - Inches(0.48), Inches(0.3))
        write(tf, foot, size=Pt(10.5), color=TEXT_MUTE, italic=True, space_after=0)

    fy = y + Inches(2.86)
    rect(s, M_L, fy, CONTENT_W, Inches(1.14), fill=BG_DEEP, line=STROKE_HI)
    label(s, M_L + Inches(0.3), fy + Inches(0.2), Inches(6), "THE CATCH",
          color=MINT, size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    _, tf = textbox(s, M_L + Inches(0.3), fy + Inches(0.5), CONTENT_W - Inches(0.6),
                    Inches(0.6))
    write(tf, "Three of these four only exist as text you paste into the window. "
              "“Giving the agent memory” always means deciding what to retrieve and "
              "what to leave out — which is section 06.",
          size=SZ_BODY, color=TEXT_DIM, space_after=0)

    notes(s, """
MECHANISM (4 min) — NEW. Students arrive thinking memory is a feature you switch on.

The reveal is the bottom band: episodic, semantic and procedural memory are all just
*strings you choose to put in the prompt*. The model has no memory at all between
calls. Every framework's `Memory` class is, underneath, a function that decides which
strings to paste in.

Concrete example worth saying: ChatGPT "remembering" your name is a database row that
gets prepended to your system prompt. That is the entire trick.

In the notebook we build working memory (a Python list) and a crude episodic memory
(save_note / read_notes) so they see both.
""")


def s27_execution_deep(deck):
    s = _pillar_slide(
        deck, "04", "Action", AMBER,
        "The moment the agent stops proposing and starts changing things.",
        [("What it looks like", ["Files written. Commits pushed. Emails sent. "
                                 "Deployments triggered.",
                                 "The output is a side effect, not a paragraph."]),
         ("Why it is different", ["A wrong answer is embarrassing. A wrong action is "
                                  "an incident.",
                                  "Reversibility is the property to design for."]),
         ("Keeping it safe", ["Dry-run mode. Scoped credentials. A human gate on "
                              "anything destructive.",
                              "Let it open the PR. Don't let it merge the PR."])],
        "“Let it open the PR, not merge it” generalises further than it looks. Almost "
        "every safe agent design is some version of that sentence.")
    notes(s, """
PILLAR 04 (2 min). End the pillar run on the PR line — it is the one people write down.

If someone asks about full autonomy, be straight: it exists, it works in narrow
well-tested domains, and the blast radius is the thing you are actually choosing.

We implement exactly this in the notebook — send_email sits behind an approval gate
and defaults to dry-run.
""")


def s28_model_choice(deck):
    s = deck.slide()
    title(s, "Picking the model for the job", eyebrow_text="Anatomy", accent=VIOLET)
    subtitle(s, "Not one model for the whole system. Different roles, different budgets.")

    rows = [
        ("Hard reasoning, long horizons", "frontier tier", "Planner and critic roles — where a wrong call is expensive", VIOLET),
        ("The everyday workhorse", "mid tier", "Most agents, most of the time. Strong tool use at sane cost", CYAN),
        ("High volume, low stakes", "small / fast tier", "Classification, extraction, routing — anything you run thousands of times", MINT),
        ("Multimodal input", "vision-capable", "When the task genuinely starts from an image, video or PDF", AMBER),
        ("Self-hosted or cost-floored", "open weights", "Data cannot leave, or per-token economics dominate", TEXT_DIM),
    ]
    y = BODY_Y + Inches(0.42)
    h = Inches(0.72)
    for use, tier, why, accent in rows:
        rect(s, M_L, y, CONTENT_W, h, fill=PANEL, line=STROKE)
        b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, M_L, y, Pt(3), h)
        _fill(b, accent)
        _line(b, None)
        b.shadow.inherit = False
        _, tf = textbox(s, M_L + Inches(0.3), y + Inches(0.22), Inches(3.5), Inches(0.34))
        write(tf, use, size=SZ_BODY, color=TEXT, bold=True, space_after=0)
        _, tf = textbox(s, M_L + Inches(4.0), y + Inches(0.22), Inches(2.5), Inches(0.34))
        write(tf, tier, size=SZ_BODY, color=accent, bold=True, font=FONT_MONO, space_after=0)
        _, tf = textbox(s, M_L + Inches(6.7), y + Inches(0.23), Inches(5.0), Inches(0.34))
        write(tf, why, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
        y += h + Inches(0.1)

    _, tf = textbox(s, M_L, y + Inches(0.06), CONTENT_W, Inches(0.34))
    write(tf, "Start on the strongest model to prove the task is possible at all. Then "
              "cheapen it role by role until quality moves.",
          size=SZ_BODY_SM, color=TEXT_MUTE, italic=True, space_after=0)

    notes(s, """
CHOICE (3 min). Deliberately written as tiers, not model names — names go stale inside
a term and someone in the room will have a newer one.

The bottom line is the actionable and counter-intuitive bit: do not start cheap. If a
task fails on the strongest model you have a task problem, not a cost problem, and you
will burn a day optimising the wrong thing.

In today's notebook we use a mid-tier model for the loop and a frontier model for the
judge in notebook 02 — mention that when you get there.
""")


# ========================================================== 04 DEMOS

def s29_div4(deck):
    s = divider(deck, "04", "Section four · 35 minutes", "Watch one actually run",
                "Once on a canvas so you can see the shape. Once in a notebook so you "
                "can see the code.", accent=MINT)
    notes(s, """
TRANSITION. Two demos back to back, deliberately in this order. n8n shows the *shape*
of an agent in thirty seconds with no syntax. The notebook shows there is no magic
underneath. Seeing them in that order is what makes the notebook land.
""")


def s30_demo_n8n(deck):
    s = deck.slide()
    title(s, "Demo 1 — the agent on a canvas", eyebrow_text="n8n · live", accent=MINT)
    subtitle(s, "Same four pillars, drawn as boxes you can point at.")

    xs, w = cols(2, gap=Inches(0.5))

    rect(s, xs[0], BODY_Y + Inches(0.34), w, Inches(3.85), fill=PANEL, line=STROKE)
    label(s, xs[0] + Inches(0.32), BODY_Y + Inches(0.6), w - Inches(0.64),
          "What to look at on screen", color=MINT, size=Pt(17), align=PP_ALIGN.LEFT,
          bold=True)
    y = BODY_Y + Inches(1.12)
    for k, v, accent in [
        ("AI Agent node", "the loop itself — everything else plugs into it", MINT),
        ("Chat Model", "pillar 01: the brain doing the planning", CYAN),
        ("Tool ×N", "pillar 02: each one a separate wire in", VIOLET),
        ("Memory", "pillar 03: the buffer that survives turns", MINT),
        ("Output / action node", "pillar 04: where it touches the world", AMBER),
    ]:
        _, tf = textbox(s, xs[0] + Inches(0.32), y, Inches(1.9), Inches(0.3))
        write(tf, k, size=SZ_BODY_SM, color=accent, bold=True, space_after=0)
        _, tf = textbox(s, xs[0] + Inches(2.34), y, w - Inches(2.7), Inches(0.4))
        write(tf, v, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
        y += Inches(0.58)

    rect(s, xs[0] + Inches(0.32), y + Inches(0.1), w - Inches(0.64), Inches(0.62),
         fill=BG_DEEP, line=CORAL)
    _, tf = textbox(s, xs[0] + Inches(0.5), y + Inches(0.26), w - Inches(1.0), Inches(0.4))
    write(tf, "Open the node's execution log. The loop is visible, step by step.",
          size=SZ_BODY_SM, color=CORAL, space_after=0)

    rect(s, xs[1], BODY_Y + Inches(0.34), w, Inches(3.85), fill=PANEL_HI, line=STROKE_HI)
    label(s, xs[1] + Inches(0.32), BODY_Y + Inches(0.6), w - Inches(0.64),
          "The question to ask the room", color=CYAN, size=Pt(17), align=PP_ALIGN.LEFT,
          bold=True)
    _, tf = textbox(s, xs[1] + Inches(0.32), BODY_Y + Inches(1.14), w - Inches(0.64),
                    Inches(0.9))
    write(tf, "“A normal n8n workflow is not an agent. This one is. What changed?”",
          size=Pt(17), color=CYAN, italic=True, space_after=0, line_spacing=1.2)
    _, tf = textbox(s, xs[1] + Inches(0.32), BODY_Y + Inches(2.16), w - Inches(0.64),
                    Inches(1.8))
    write(tf, [
        ("The answer: in a normal workflow you drew the arrows. In this one the model "
         "picks which tool fires and how many times.",
         {"size": SZ_BODY, "color": TEXT_DIM, "space_after": Pt(12)}),
        ("Control flow moved from the canvas into the model. That is the whole "
         "difference, and it is the same difference as architecture 2 → 3.",
         {"size": SZ_BODY, "color": TEXT_MUTE}),
    ])

    notes(s, """
DEMO 1 (12 min). Placeholder slide — the real content is the n8n canvas.

Suggested run: build it live rather than opening a finished one. Chat trigger → AI
Agent → attach an OpenAI chat model → attach a search tool → run it → then attach a
second tool and a memory node and run the same prompt again so they see the behaviour
change.

Do not debug live for more than ninety seconds. If it breaks, say what you expected
and move to the notebook — the notebook is the substance.

Land the question on the right before you switch tabs. It is the bridge into demo 2.
""")


def s31_n8n_debrief(deck):
    s = deck.slide()
    title(s, "What the canvas was hiding", eyebrow_text="Demo 1 · debrief", accent=MINT)
    subtitle(s, "Every box you just saw is a few lines of Python. We are about to write them.")

    y = table(s, M_L, BODY_Y + Inches(0.2), CONTENT_W,
              ["On the n8n canvas", "In the code we write next", "Pillar"],
              [["AI Agent node", "a while loop with a step budget", "the loop"],
               ["Chat Model node", "client.chat.completions.create(...)", "01 planning"],
               ["Tool node", "a Python function + a JSON schema", "02 tools"],
               ["Memory node", "a list called `messages`", "03 memory"],
               ["Output / action node", "the function that actually does something", "04 action"],
               ["“Max iterations” setting", "if steps > MAX_STEPS: stop", "guardrail"]],
              col_ratios=[1.2, 1.5, 0.8], row_h=Inches(0.56), accent=MINT)

    rect(s, M_L, y + Inches(0.28), CONTENT_W, Inches(0.84), fill=BG_DEEP, line=CYAN_DEEP)
    _, tf = textbox(s, M_L + Inches(0.32), y + Inches(0.48), CONTENT_W - Inches(0.64),
                    Inches(0.5))
    write(tf, "Low-code tools are not a different technology. They are this code with a "
              "drag-and-drop skin — which is exactly why it is worth writing it once by hand.",
          size=SZ_BODY, color=CYAN, bold=True, space_after=0)

    notes(s, """
DEBRIEF (3 min). This table is the hinge of the whole session. Read it right to left:
every node they just clicked corresponds to something they are about to type.

If anyone in the room is a low-code sceptic, this is where you win them. If anyone is a
low-code enthusiast, this is where you show them what is under the node.
""")


def s32_demo_hook(deck):
    s = deck.slide()
    title(s, "Demo 2 — start from something that fails",
          eyebrow_text="Notebook · live", accent=CYAN)

    xs, w = cols(2, gap=Inches(0.5))

    label(s, xs[0], BODY_Y - Inches(0.02), w, "CELL 1 — A PERFECTLY REASONABLE QUESTION",
          color=TEXT_MUTE, size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    code_block(s, xs[0], BODY_Y + Inches(0.3), w, Inches(1.5), [
        "ask(\"What were the top three AI news",
        "     stories this week, with sources?\")",
    ], size=Pt(12))

    label(s, xs[0], BODY_Y + Inches(2.0), w, "WHAT COMES BACK", color=TEXT_MUTE,
          size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    rect(s, xs[0], BODY_Y + Inches(2.32), w, Inches(1.9), fill=PANEL, line=CORAL)
    _, tf = textbox(s, xs[0] + Inches(0.3), BODY_Y + Inches(2.56), w - Inches(0.6),
                    Inches(1.5))
    write(tf, [
        ("Either a refusal — “I don't have access to real-time information” —",
         {"size": SZ_BODY_SM, "color": TEXT_DIM, "space_after": Pt(10)}),
        ("or, worse, three fluent, specific, completely invented headlines.",
         {"size": SZ_BODY_SM, "color": CORAL, "space_after": Pt(10)}),
        ("Both are the same failure. The model has no way to go and look.",
         {"size": SZ_BODY_SM, "color": TEXT_MUTE}),
    ])

    label(s, xs[1], BODY_Y - Inches(0.02), w, "SO WE BUILD OUT OF IT",
          color=TEXT_MUTE, size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    y = BODY_Y + Inches(0.3)
    for num, head, body, accent in [
        ("A", "You search, then paste", "works — but you decided to search", TEXT_DIM),
        ("B", "Give it a tool", "it asks for the search. Still one turn.", VIOLET),
        ("C", "Wrap it in a loop", "now it can search, read, search again", MINT),
        ("D", "Add memory + guardrails", "and it is an agent, in ~40 lines", CYAN),
    ]:
        rect(s, xs[1], y, w, Inches(0.92), fill=PANEL, line=STROKE)
        label(s, xs[1] + Inches(0.26), y + Inches(0.3), Inches(0.4), num, color=accent,
              size=Pt(16), align=PP_ALIGN.LEFT, bold=True)
        _, tf = textbox(s, xs[1] + Inches(0.76), y + Inches(0.18), w - Inches(1.0), Inches(0.3))
        write(tf, head, size=SZ_BODY, color=TEXT, bold=True, space_after=0)
        _, tf = textbox(s, xs[1] + Inches(0.76), y + Inches(0.5), w - Inches(1.0), Inches(0.3))
        write(tf, body, size=Pt(11), color=TEXT_DIM, space_after=0)
        y += Inches(1.0)

    notes(s, """
DEMO 2 SETUP (2 min). Run cell 1 live before showing this slide if you can — whatever
the model says becomes your material.

If it hallucinates headlines, that is the best possible outcome: read one out and ask
the room how they would know it was false. The answer is that they'd have to go and
check — which is precisely what we are about to let the model do for itself.

Do not skip step A. Doing retrieval by hand first is what makes step B feel like
handing over a decision rather than adding a feature.
""")


def s33_notebook_roadmap(deck):
    s = deck.slide()
    title(s, "What we type, in order", eyebrow_text="01_agent_from_scratch.ipynb",
          accent=CYAN)
    subtitle(s, "No framework. Just openai, requests, and a while loop.")

    xs, w = cols(4, gap=Inches(0.26))
    cells = [
        [("1", "The wall", "Ask for live info. Watch it fail or fabricate.", CORAL),
         ("2", "Manual retrieval", "Call Tavily yourself, paste it in. It works — but you chose to search.", AMBER)],
        [("3", "Hand over the decision", "Define web_search as a schema. The model asks for it. Nothing runs yet.", VIOLET),
         ("4", "The loop", "while + dispatch + append. This is the cell that matters.", MINT)],
        [("5", "More tools", "calculator, current_time. Now routing is a real choice.", CYAN),
         ("6", "Memory", "messages across turns, then save_note / read_notes.", MINT)],
        [("7", "Trace it", "Print thought / action / observation and a running cost.", CYAN),
         ("8", "Guardrails", "Step cap, budget cap, and send_email behind a human gate.", AMBER)],
    ]
    y = BODY_Y + Inches(0.42)
    for x, pair in zip(xs, cells):
        yy = y
        for num, head, body, accent in pair:
            rect(s, x, yy, w, Inches(1.72), fill=PANEL, line=STROKE)
            b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, yy, w, Pt(3))
            _fill(b, accent)
            _line(b, None)
            b.shadow.inherit = False
            label(s, x + Inches(0.24), yy + Inches(0.24), Inches(0.4), num,
                  color=accent, size=Pt(15), align=PP_ALIGN.LEFT, bold=True)
            _, tf = textbox(s, x + Inches(0.66), yy + Inches(0.24), w - Inches(0.9), Inches(0.3))
            write(tf, head, size=SZ_BODY_SM, color=TEXT, bold=True, space_after=0)
            _, tf = textbox(s, x + Inches(0.24), yy + Inches(0.68), w - Inches(0.48), Inches(0.9))
            write(tf, body, size=Pt(10.5), color=TEXT_DIM, space_after=0)
            yy += Inches(1.84)

    rect(s, M_L, y + Inches(3.82), CONTENT_W, Inches(0.72), fill=BG_DEEP, line=CYAN_DEEP)
    _, tf = textbox(s, M_L + Inches(0.32), y + Inches(4.0), CONTENT_W - Inches(0.64),
                    Inches(0.44))
    write(tf, "Two keys needed: OPENAI_API_KEY and TAVILY_API_KEY. Tavily's free tier "
              "is plenty — get one now if you haven't.",
          size=SZ_BODY_SM, color=CYAN, space_after=0)

    notes(s, """
ROADMAP (2 min, then ~18 min of live coding). Show this, then leave it — you are in
the notebook from here.

Pacing: cells 1–3 fast, cell 4 slowly and deliberately (it is the whole session), 5–8
at conversational speed. If you are running late, cut cell 6's long-term memory half
and cell 8's budget counter — keep the human gate, it sets up section 07.

Make them type cell 4 rather than run it. Muscle memory matters here.
""")


def s34_notebook_debrief(deck):
    s = deck.slide()
    title(s, "Forty lines and no framework", eyebrow_text="Demo 2 · debrief", accent=MINT)

    xs, w = cols(3)
    for x, (lab, body, accent) in zip(xs, [
        ("What you just wrote", ["A schema, a dispatch dict, and a while loop with a "
                                 "counter.",
                                 "Nothing in it is AI. The AI is one function call "
                                 "inside it."], MINT),
        ("What frameworks add", ["Retries, streaming, tracing, typed outputs, handoffs, "
                                 "persistence.",
                                 "Real value — but it is ergonomics on top of this "
                                 "loop, not a different idea."], CYAN),
        ("What you now own", ["When it misbehaves you know which of the four moving "
                              "parts to look at.",
                              "That is the difference between using agents and "
                              "debugging them."], VIOLET),
    ]):
        card(s, x, BODY_Y + Inches(0.2), w, Inches(2.1), lab, body, accent=accent,
             body_size=SZ_BODY_SM, pad=Inches(0.26))

    y = BODY_Y + Inches(2.6)
    label(s, M_L, y, CONTENT_W, "AND THE THINGS THAT WENT WRONG — WRITE THESE DOWN",
          color=TEXT_MUTE, size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    xs2, w2 = cols(4, gap=Inches(0.26))
    for x, (t, body) in zip(xs2, [
        ("Looped on one tool", "Same search, three times. Fix: better description, or "
                               "cap repeats."),
        ("Malformed arguments", "Model invented a parameter. Fix: validate before you "
                                "execute."),
        ("Context ballooned", "Raw tool output filled the window. Fix: summarise and drop."),
        ("Confidently wrong", "Right format, wrong content. Fix: that is section 07."),
    ]):
        rect(s, x, y + Inches(0.34), w2, Inches(1.34), fill=PANEL, line=CORAL, line_pt=1)
        _, tf = textbox(s, x + Inches(0.24), y + Inches(0.54), w2 - Inches(0.48), Inches(0.3))
        write(tf, t, size=SZ_BODY_SM, color=CORAL, bold=True, space_after=0)
        _, tf = textbox(s, x + Inches(0.24), y + Inches(0.9), w2 - Inches(0.48), Inches(0.7))
        write(tf, body, size=Pt(10.5), color=TEXT_DIM, space_after=0)

    notes(s, """
DEBRIEF (3 min). The bottom row is the honest half and it is worth more than the top
row. Fill it in live with whatever actually broke during the demo — if something
embarrassing happened, keep it on screen.

"Right format, wrong content" is the hand-off into section 07: the output passed every
check your code could make, and was still wrong. That is why we need evaluation.
""")


def s35_reality_check(deck):
    s = deck.slide()
    title(s, "This is not a preview of something", eyebrow_text="Reality check",
          accent=AMBER)
    subtitle(s, "Two artefacts from the last couple of years, no commentary needed.")

    xs, w = cols(2, gap=Inches(0.44))

    pic = s.shapes.add_picture(str(ASSETS / "job_ai_agents_only.png"), xs[0],
                               BODY_Y + Inches(0.42), width=w)
    label(s, xs[0], BODY_Y + Inches(0.12), w, "A JOB POST THAT EXCLUDES HUMANS",
          color=TEXT_MUTE, size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    cap_y = min(BODY_Y + Inches(0.42) + pic.height + Inches(0.2), Inches(5.9))
    _, tf = textbox(s, xs[0], cap_y, w, Inches(0.8))
    write(tf, "Work posted for agents to bid on, with humans explicitly excluded. "
              "Whatever you think of it, it exists.",
          size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)

    pic2 = s.shapes.add_picture(str(ASSETS / "swebench.png"), xs[1],
                                BODY_Y + Inches(0.42), width=w)
    label(s, xs[1], BODY_Y + Inches(0.12), w, "CODING AGENTS ON REAL GITHUB ISSUES",
          color=TEXT_MUTE, size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    _, tf = textbox(s, xs[1], min(BODY_Y + Inches(0.42) + pic2.height + Inches(0.2),
                                  Inches(5.9)), w, Inches(0.8))
    write(tf, "SWE-Bench draws from actual issues in real repositories. Don't quote a "
              "number — watch the slope.",
          size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)

    notes(s, """
REALITY CHECK (3 min). Optional — drop it first if you are behind.

Two rules. Do not quote a benchmark figure; someone will have a fresher one and you
lose the room. And do not editorialise about jobs — show the artefact, let them react,
move on.

The useful framing if it comes up: agents are very good at the well-specified middle
of a problem and poor at deciding which problem to solve. That is not a temporary
state of affairs, and it is where the room's job goes.
""")


# ======================================================== 05 AGENTIC PATTERNS

def s36_div5(deck):
    s = divider(deck, "05", "Section five · 25 minutes", "Five agentic patterns",
                "From “the human wires everything” to “the model writes and runs its "
                "own code”.", accent=MINT)

    x = W - M_R - Inches(4.5)
    rect(s, x, Inches(2.2), Inches(4.5), Inches(3.05), fill=PANEL, line=STROKE)
    label(s, x + Inches(0.3), Inches(2.5), Inches(3.9), "AI AGENT  vs  AGENTIC AI",
          color=MINT, size=SZ_LABEL, align=PP_ALIGN.LEFT, bold=True)
    _, tf = textbox(s, x + Inches(0.3), Inches(2.98), Inches(3.9), Inches(2.0))
    write(tf, [
        ("An AI agent is a thing — a specific entity you can point at and run.",
         {"size": SZ_BODY_SM, "color": TEXT_DIM, "space_after": Pt(12)}),
        ("Agentic AI is a property — how much agency a system has, measured on a "
         "spectrum.", {"size": SZ_BODY_SM, "color": TEXT_DIM, "space_after": Pt(12)}),
        ("The five patterns that follow are that spectrum, from least to most.",
         {"size": SZ_BODY_SM, "color": TEXT_MUTE}),
    ])

    notes(s, """
TRANSITION (2 min). The agent-vs-agentic distinction sounds pedantic until someone
asks "is Cursor an agent?" — the honest answer is "it is agentic to about level three",
and that only parses if you have this slide.

Tell them the ladder at the end of the section is the one to photograph.
""")


def _pattern(deck, idx, name, control, human_does, llm_does, image):
    s = deck.slide()
    title(s, name, eyebrow_text=f"Pattern {idx} of 5 · agentic patterns", accent=MINT)
    meter(s, W - M_R - Inches(2.75), Inches(0.9), idx, 5, color=MINT,
          caption="autonomy")

    pic = s.shapes.add_picture(str(ASSETS / image), 0, Inches(1.62), height=Inches(3.42))
    pic.left = int((W - pic.width) / 2)

    y = Inches(5.24)
    xs, w = cols(3)
    for x, (lab, body, accent) in zip(xs, [
        ("The human defines", human_does, TEXT_DIM),
        ("The LLM decides", llm_does, MINT),
        ("Who is in control", control, CYAN),
    ]):
        card(s, x, y, w, Inches(1.32), lab, body, accent=accent,
             body_size=SZ_BODY_SM, pad=Inches(0.24))
    return s


def s37_p1(deck):
    s = _pattern(deck, 1, "Basic responder", "Entirely the human.",
                 "Every step of the flow, start to finish.",
                 "Nothing about control flow. It only produces text.", "pattern_basic.png")
    notes(s, """
PATTERN 1 (2 min). Where most teams already are, and they call it AI. Say that without
judgement — it is genuinely useful, it is just not an agent.

Diagnostic for the room: if you replaced the LLM with a very fast human typist, would
the program work the same way? If yes, you are at pattern 1.
""")


def s38_p2(deck):
    s = _pattern(deck, 2, "Router", "Mostly the human — the LLM only chooses a branch.",
                 "Every possible path, and the code inside each one.",
                 "Which single path this input should take.", "pattern_router.png")
    notes(s, """
PATTERN 2 (2 min). Hugely underrated in production. Deterministic where it matters,
flexible exactly where you want flexibility.

Recommend it directly: if you are building your first LLM feature and it has to be
reliable, build a router, not an agent. You can always add autonomy later.

Forward reference: the Week 13 support-ticket router project is exactly this pattern,
implemented as a LangGraph.
""")


def s39_p3(deck):
    s = _pattern(deck, 3, "Tool calling", "Shared — you own the tools, it owns the choices.",
                 "The set of tools available, and what each one is allowed to do.",
                 "Which tool to call, with what arguments, and when to stop.",
                 "pattern_toolcalling.png")
    notes(s, """
PATTERN 3 (2 min). The first genuinely agentic pattern, and the one we built in the
notebook an hour ago. Point that out explicitly — they have already implemented rung
three from scratch.

Two things go wrong in practice: the model invents an argument the tool never
accepted, and the model loops on the same call. Both are handled by validating
arguments before execution and capping iterations. They saw both.
""")


def s40_p4(deck):
    s = _pattern(deck, 4, "Multi-agent", "Shared — you design the team, it runs the team.",
                 "The roles, the tools each role gets, and how work is handed over.",
                 "Who works next, what they are given, and when the work is good enough.",
                 "pattern_multiagent.png")
    notes(s, """
PATTERN 4 (2 min). The pattern everyone wants to start at, and almost nobody should.

Be blunt: multi-agent buys you specialisation and a critic, and costs you N times the
tokens, N times the latency and a much harder debugging story. Use it when a single
agent's context genuinely cannot hold the job, or when you want an independent
reviewer.

This is where weeks 11 and 13 live — handoffs in the Agents SDK, and a real team of
five in the final LangGraph project.
""")


def s41_p5(deck):
    s = _pattern(deck, 5, "Autonomous",
                 "The LLM, almost entirely. You set the goal and the boundary.",
                 "The goal, the sandbox, and the budget. Not the method.",
                 "Everything else — including writing and running code you never saw.",
                 "pattern_autonomous.png")
    notes(s, """
PATTERN 5 (2 min). Claude Code in plan-and-execute mode is the closest thing most of
the room will have touched.

Be precise about the risk: it is not that the model is malicious, it is that it will
run code you never read against whatever credentials the shell happens to have. Your
controls are the sandbox and the budget — which is exactly why section 07 exists.
""")


def s42_ladder(deck):
    s = deck.slide()
    title(s, "The ladder, and where your tools sit", eyebrow_text="Recap")
    subtitle(s, "Pick the lowest rung that solves your problem. Autonomy you don't need is risk you didn't have to take.")

    xs, w = cols(5, gap=Inches(0.24))
    rungs = [
        ("01", "Basic\nresponder", "Human drives\neverything", "A prompt in your app", TEXT_DIM),
        ("02", "Router", "LLM picks\na branch", "Support triage, intent routing", CYAN),
        ("03", "Tool\ncalling", "LLM picks tools\nand arguments", "Today's notebook. Cursor.", VIOLET),
        ("04", "Multi-\nagent", "LLM controls\nthe flow", "Weeks 11 and 13", MINT),
        ("05", "Autonomous", "LLM writes and\nruns new code", "Claude Code at full tilt", AMBER),
    ]
    base_y = BODY_Y + Inches(0.62)
    for i, (x, (num, name, what, egs, accent)) in enumerate(zip(xs, rungs)):
        h = Inches(2.5) + i * Inches(0.24)
        y = base_y + (Inches(2.5) + 4 * Inches(0.24)) - h
        rect(s, x, y, w, h, fill=PANEL if i < 3 else PANEL_HI, line=STROKE)
        b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, Pt(3))
        _fill(b, accent)
        _line(b, None)
        b.shadow.inherit = False
        _, tf = textbox(s, x + Inches(0.22), y + Inches(0.24), w - Inches(0.44), Inches(0.34))
        write(tf, num, size=Pt(20), color=accent, bold=True, space_after=0)
        _, tf = textbox(s, x + Inches(0.22), y + Inches(0.72), w - Inches(0.44), Inches(0.7))
        write(tf, name.split("\n"), size=Pt(15), color=TEXT, bold=True,
              space_after=Pt(1), line_spacing=1.08)
        _, tf = textbox(s, x + Inches(0.22), y + Inches(1.5), w - Inches(0.44), Inches(0.66))
        write(tf, what.split("\n"), size=Pt(11), color=TEXT_DIM, space_after=Pt(1))
        _, tf = textbox(s, x + Inches(0.22), y + h - Inches(0.9), w - Inches(0.44), Inches(0.7))
        write(tf, egs, size=Pt(11), color=accent, space_after=0)

    _, tf = textbox(s, M_L, base_y + Inches(3.78), CONTENT_W, Inches(0.34))
    write(tf, "Autonomy increases left to right. So does the blast radius when it is wrong.",
          size=SZ_BODY, color=TEXT_MUTE, italic=True, space_after=0)

    notes(s, """
RECAP (3 min). Tell them to photograph this one. It is the map for weeks 11 to 13 and
the thing they will use at work.

Two questions to leave them with: which rung is your current project on, and is it
there because you chose it or because the tutorial you followed was?
""")


# ================================================ 06 PROMPT & CONTEXT ENGINEERING

def s43_div6(deck):
    s = divider(deck, "06", "Section six · 20 minutes",
                "Prompt and context engineering",
                "For a single call you write a prompt. For an agent you curate a window "
                "that changes on every step.", accent=AMBER)
    notes(s, """
TRANSITION. They have done prompting already, in week five, for one-shot calls. This
section is the agent-specific version, and the framing is what makes it worth twenty
minutes rather than a recap.
""")


def s44_the_shift(deck):
    s = deck.slide()
    title(s, "The question changes", eyebrow_text="Prompt → context", accent=AMBER)

    xs, w = cols(2, gap=Inches(0.5))

    rect(s, xs[0], BODY_Y + Inches(0.2), w, Inches(3.6), fill=PANEL, line=STROKE)
    label(s, xs[0] + Inches(0.34), BODY_Y + Inches(0.48), w - Inches(0.68),
          "Prompt engineering", color=TEXT_DIM, size=Pt(19), align=PP_ALIGN.LEFT, bold=True)
    _, tf = textbox(s, xs[0] + Inches(0.34), BODY_Y + Inches(0.94), w - Inches(0.68), Inches(0.5))
    write(tf, "“What do I write so this one call goes well?”", size=SZ_BODY,
          color=TEXT, italic=True, space_after=0)
    bullets(s, xs[0] + Inches(0.38), BODY_Y + Inches(1.6), w - Inches(0.76),
            ["One author: you.", "One moment: before the call.",
             "You can read the whole thing.",
             "Fix it by rewriting words."], accent=TEXT_MUTE, size=SZ_BODY_SM,
            step=Inches(0.48))

    rect(s, xs[1], BODY_Y + Inches(0.2), w, Inches(3.6), fill=PANEL_HI, line=AMBER,
         line_pt=1.4)
    label(s, xs[1] + Inches(0.34), BODY_Y + Inches(0.48), w - Inches(0.68),
          "Context engineering", color=AMBER, size=Pt(19), align=PP_ALIGN.LEFT, bold=True)
    _, tf = textbox(s, xs[1] + Inches(0.34), BODY_Y + Inches(0.94), w - Inches(0.68), Inches(0.5))
    write(tf, "“What is in the window at step 7, and who put it there?”",
          size=SZ_BODY, color=AMBER, italic=True, space_after=0)
    bullets(s, xs[1] + Inches(0.38), BODY_Y + Inches(1.6), w - Inches(0.76),
            ["Many authors: you, the tools, the model itself.",
             "Every step, and it grows each time.",
             "Nobody has read step 7's window. It didn't exist at design time.",
             "Fix it by deciding what to keep and what to drop."], accent=AMBER,
            size=SZ_BODY_SM, step=Inches(0.48))

    _, tf = textbox(s, M_L, BODY_Y + Inches(4.0), CONTENT_W, Inches(0.5))
    write(tf, "You still write prompts. You just no longer control the whole input — "
              "most of it arrives at runtime from tools you didn't run by hand.",
          size=SZ_BODY, color=CYAN, bold=True, space_after=0)

    notes(s, """
THE FRAME (4 min). Get this reframe right and the rest of the section teaches itself.

The sentence that lands: at step seven, most of what the model is reading was written
by a tool, not by you. You never saw it. You cannot proofread it. All you can control
is the policy for what gets kept.

Callback to the notebook: by cell 7, our messages list was several thousand tokens of
raw search results, and we never typed a word of it.
""")


def s45_system_prompt(deck):
    s = deck.slide()
    title(s, "Anatomy of an agent's system prompt", eyebrow_text="Six blocks",
          accent=AMBER)
    subtitle(s, "Not a personality. An operating manual the model re-reads every single step.")

    xs, w = cols(3, gap=Inches(0.3))
    blocks = [
        ("01 Role & scope", CYAN, "Who it is and what it is responsible for.",
         "“You are a research assistant for an engineering team.”"),
        ("02 Tool policy", VIOLET, "When to reach for a tool — and when not to.",
         "“Always search before answering anything time-sensitive. Never guess a number.”"),
        ("03 Constraints", CORAL, "Hard limits, in the imperative.",
         "“Never call send_email without explicit approval in the last message.”"),
        ("04 Stopping condition", MINT, "What finished looks like. Agents over-run without this.",
         "“Stop once you have three sources that agree. Do not keep searching.”"),
        ("05 Output contract", AMBER, "Shape of the final answer, so downstream code can parse it.",
         "“Return markdown: Summary, Findings (bulleted, with URLs), Confidence.”"),
        ("06 Failure behaviour", TEXT_DIM, "What to do when it can't. Otherwise it invents.",
         "“If a tool fails twice, stop and report what you tried.”"),
    ]
    y = BODY_Y + Inches(0.46)
    for i, (x, (name, accent, what, eg)) in enumerate(zip(xs * 2, blocks)):
        yy = y + (i // 3) * Inches(2.18)
        rect(s, x, yy, w, Inches(1.96), fill=PANEL, line=STROKE)
        b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, yy, Pt(3), Inches(1.96))
        _fill(b, accent)
        _line(b, None)
        b.shadow.inherit = False
        _, tf = textbox(s, x + Inches(0.26), yy + Inches(0.22), w - Inches(0.5), Inches(0.3))
        write(tf, name, size=SZ_BODY_SM, color=accent, bold=True, space_after=0)
        _, tf = textbox(s, x + Inches(0.26), yy + Inches(0.55), w - Inches(0.5), Inches(0.34))
        write(tf, what, size=Pt(10.5), color=TEXT_DIM, space_after=0)
        _, tf = textbox(s, x + Inches(0.26), yy + Inches(1.02), w - Inches(0.5), Inches(0.84))
        write(tf, eg, size=Pt(10.5), color=TEXT_MUTE, italic=True, space_after=0)

    notes(s, """
STRUCTURE (5 min). Block 04 is the one nobody writes and everybody needs. An agent with
no stopping condition keeps going until it hits your step cap — which looks like a bug
in the loop and is actually a gap in the prompt.

Block 06 is second most missed. Without it, a failed tool call gets papered over with a
plausible invention, because that is what the model does when it has nothing.

Live exercise if you have time: take the system prompt from the notebook, ask the room
which of the six blocks is missing, add it, re-run, watch the behaviour change.
""")


def s46_tool_descriptions(deck):
    s = deck.slide()
    title(s, "Your tool descriptions are prompts", eyebrow_text="Highest-return fix",
          accent=VIOLET)
    subtitle(s, "Same model, same code, same question. Only the description string changed.")

    xs, w = cols(2, gap=Inches(0.44))

    label(s, xs[0], BODY_Y + Inches(0.2), w, "BEFORE", color=CORAL, size=SZ_EYEBROW,
          align=PP_ALIGN.LEFT, bold=True)
    code_block(s, xs[0], BODY_Y + Inches(0.5), w, Inches(1.1), [
        '"description": "Searches for information"',
    ], size=Pt(11))
    rect(s, xs[0], BODY_Y + Inches(1.76), w, Inches(2.3), fill=PANEL, line=CORAL)
    label(s, xs[0] + Inches(0.28), BODY_Y + Inches(1.98), w - Inches(0.56),
          "What the agent did", color=CORAL, size=SZ_BODY_SM, align=PP_ALIGN.LEFT,
          bold=True)
    bullets(s, xs[0] + Inches(0.3), BODY_Y + Inches(2.36), w - Inches(0.6),
            ["Called it for things already in the conversation.",
             "Re-ran the same query three times.",
             "Passed a `date` argument that does not exist."],
            accent=CORAL, size=SZ_BODY_SM, step=Inches(0.52))

    label(s, xs[1], BODY_Y + Inches(0.2), w, "AFTER", color=MINT, size=SZ_EYEBROW,
          align=PP_ALIGN.LEFT, bold=True)
    code_block(s, xs[1], BODY_Y + Inches(0.5), w, Inches(1.1), [
        '"description": "Search the live web for',
        '  current information. Use ONLY for facts',
        '  after your training cutoff. One query',
        '  per call. Returns title, url, snippet."',
    ], size=Pt(11))
    rect(s, xs[1], BODY_Y + Inches(1.76), w, Inches(2.3), fill=PANEL_HI, line=MINT)
    label(s, xs[1] + Inches(0.28), BODY_Y + Inches(1.98), w - Inches(0.56),
          "What changed", color=MINT, size=SZ_BODY_SM, align=PP_ALIGN.LEFT, bold=True)
    bullets(s, xs[1] + Inches(0.3), BODY_Y + Inches(2.36), w - Inches(0.6),
            ["“ONLY for facts after your cutoff” kills the wasted calls.",
             "“One query per call” kills the repeat loop.",
             "Naming the return shape stops invented arguments."],
            accent=MINT, size=SZ_BODY_SM, step=Inches(0.52))

    _, tf = textbox(s, M_L, BODY_Y + Inches(4.3), CONTENT_W, Inches(0.5))
    write(tf, "Write the description for a competent new joiner who cannot ask you a "
              "follow-up question. Say when to use it, when not to, and what comes back.",
          size=SZ_BODY, color=VIOLET, bold=True, space_after=0)

    notes(s, """
THE PRACTICAL ONE (4 min). If they take one habit from this session, make it this.

Say the cost framing out loud: a tool description is maybe forty tokens sent on every
turn. That is the cheapest place in the entire system to buy reliability, and almost
everyone leaves it as a five-word stub.

Optional live moment: edit the description in the notebook, re-run the same question,
and let them watch the tool-call count drop. It is a thirty-second demo with an
outsized effect on the room.
""")


def s47_context_budget(deck):
    s = deck.slide()
    title(s, "What is in the window at step 7", eyebrow_text="Context budget",
          accent=AMBER)

    xs, w = cols(2, gap=Inches(0.5))

    label(s, xs[0], BODY_Y - Inches(0.02), w, "A TYPICAL WINDOW, MID-RUN",
          color=TEXT_MUTE, size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    segs = [("System prompt", 8, CYAN), ("Tool schemas", 10, VIOLET),
            ("User goal", 2, MINT), ("Tool output (raw)", 62, CORAL),
            ("Model's own reasoning", 18, AMBER)]
    y = BODY_Y + Inches(0.34)
    bar_x = xs[0] + Inches(2.5)
    bar_w = w - Inches(2.6)
    for name, pct, accent in segs:
        _, tf = textbox(s, xs[0], y, Inches(2.4), Inches(0.3))
        write(tf, name, size=Pt(11), color=TEXT_DIM, space_after=0)
        rect(s, bar_x, y + Inches(0.04), bar_w, Inches(0.22), fill=BG_DEEP, line=None)
        fillw = max(int(bar_w * pct / 100), Inches(0.06))
        seg = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, bar_x, y + Inches(0.04), fillw,
                                 Inches(0.22))
        _fill(seg, accent)
        _line(seg, None)
        seg.shadow.inherit = False
        label(s, bar_x + fillw + Inches(0.08), y + Inches(0.02), Inches(0.7),
              f"{pct}%", color=accent, size=Pt(10), align=PP_ALIGN.LEFT, bold=True)
        y += Inches(0.5)

    rect(s, xs[0], y + Inches(0.16), w, Inches(1.2), fill=BG_DEEP, line=CORAL)
    _, tf = textbox(s, xs[0] + Inches(0.28), y + Inches(0.38), w - Inches(0.56), Inches(0.9))
    write(tf, "The biggest thing in the window is the part you never wrote and would "
              "never choose to keep — raw tool output from five steps ago.",
          size=SZ_BODY_SM, color=CORAL, space_after=0)

    label(s, xs[1], BODY_Y - Inches(0.02), w, "HOW IT FAILS, AND WHAT FIXES IT",
          color=TEXT_MUTE, size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    y = BODY_Y + Inches(0.34)
    for bad, fix in [
        ("Context rot — quality degrades as the window fills, long before you hit the limit.",
         "Summarise and drop: replace each raw tool result with two lines once you're past it."),
        ("Lost in the middle — instructions buried mid-window get ignored.",
         "Keep constraints in the system prompt; restate the goal near the end."),
        ("Tool-output bloat — one API response eats 20k tokens.",
         "Truncate and shape tool returns in your code, before they ever reach the model."),
        ("Distraction — irrelevant history pulls the model off-task.",
         "Fresh context per sub-task; hand a sub-agent only what it needs."),
    ]:
        rect(s, xs[1], y, w, Inches(1.04), fill=PANEL, line=STROKE)
        _, tf = textbox(s, xs[1] + Inches(0.26), y + Inches(0.16), w - Inches(0.52), Inches(0.4))
        write(tf, bad, size=Pt(11), color=CORAL, bold=True, space_after=0)
        _, tf = textbox(s, xs[1] + Inches(0.26), y + Inches(0.58), w - Inches(0.52), Inches(0.4))
        write(tf, fix, size=Pt(11), color=TEXT_DIM, space_after=0)
        y += Inches(1.14)

    notes(s, """
THE BUDGET (6 min). The bar chart is illustrative, not measured — say so, then say the
shape is right, because it always is.

"Context rot" is the term worth giving them: models degrade well before the advertised
limit. A 200k window is not 200k of *usable* attention, and the marketing number is
not a target.

The single most practical fix on this slide is the third one: shape tool output in your
own code. Do not return a whole API response to the model. Return the four fields that
matter. That is your code, your decision, zero model involvement.
""")


# ============================================ 07 MEASURING · HITL · JUDGE

def s48_div7(deck):
    s = divider(deck, "07", "Section seven · 25 minutes",
                "Measuring agents, and keeping humans in the loop",
                "Two runs, two different paths, both plausible. Now prove one of them "
                "was right.", accent=AMBER)
    notes(s, """
TRANSITION. Everything so far was about making an agent work once, in front of an
audience. This section is about knowing whether it works, which is a different and
harder problem.
""")


def s49_why_hard(deck):
    s = deck.slide()
    title(s, "Why your normal testing instincts break",
          eyebrow_text="The problem", accent=AMBER)

    xs, w = cols(3)
    for x, (lab, body, accent) in zip(xs, [
        ("Non-deterministic", ["Same input, two runs, two different tool sequences — and "
                               "both can be correct.",
                               "assertEqual has nothing to hold on to."], CORAL),
        ("Multi-step", ["A run is twelve decisions, not one. Step 3 was right, step 7 "
                        "was wrong, the answer looks fine.",
                        "Pass/fail hides where it broke."], AMBER),
        ("Partial credit is real", ["“Found the right data, formatted it badly” is not a "
                                    "failure, and it is not a pass.",
                                    "You need a score, not a boolean."], VIOLET),
    ]):
        card(s, x, BODY_Y + Inches(0.2), w, Inches(2.2), lab, body, accent=accent,
             body_size=SZ_BODY_SM, pad=Inches(0.26))

    y = BODY_Y + Inches(2.75)
    rect(s, M_L, y, CONTENT_W, Inches(1.62), fill=PANEL_HI, line=STROKE_HI)
    label(s, M_L + Inches(0.34), y + Inches(0.24), Inches(8),
          "AND THE ONE THAT ACTUALLY BITES", color=AMBER, size=SZ_EYEBROW,
          align=PP_ALIGN.LEFT, bold=True)
    _, tf = textbox(s, M_L + Inches(0.34), y + Inches(0.58), CONTENT_W - Inches(0.68),
                    Inches(0.9))
    write(tf, ["An agent can reach the right answer by an insane path, or take a "
               "perfectly sensible path to a wrong answer. Those are different bugs "
               "with different fixes — so you have to measure both.",
               "That is the whole reason the next slide has two columns."],
          size=SZ_BODY, color=TEXT_DIM, space_after=Pt(8))

    notes(s, """
THE PROBLEM (3 min). Open by asking how they would unit-test the notebook agent. Let
someone say "mock the LLM" — then point out that mocking the one non-deterministic
component means you are no longer testing the agent.

The bottom band is the setup for everything else in the section. Say it slowly.
""")


def s50_outcome_trajectory(deck):
    s = deck.slide()
    title(s, "Measure the destination and the route",
          eyebrow_text="Two axes", accent=AMBER)

    xs, w = cols(2, gap=Inches(0.5))

    for x, (head, sub, accent, qs, metrics) in zip(xs, [
        ("Outcome", "Did it achieve the goal?", MINT,
         ["Is the final answer correct?", "Is it in the shape we asked for?",
          "Did the side effect actually happen?"],
         [("Task success rate", "% of eval tasks fully solved"),
          ("Answer quality", "rubric score, 1–5, from a judge"),
          ("Format validity", "% parseable by downstream code")]),
        ("Trajectory", "Did it get there sanely?", CYAN,
         ["Did it call the right tools?", "In a reasonable order?",
          "Without wandering, repeating or stalling?"],
         [("Tool-call precision", "% of calls that were necessary"),
          ("Step count", "median steps vs the ideal path"),
          ("Cost & latency", "tokens and seconds per completed task")]),
    ]):
        cy = BODY_Y - Inches(0.2)
        rect(s, x, cy, w, Inches(4.5), fill=PANEL, line=accent, line_pt=1.3)
        label(s, x + Inches(0.34), cy + Inches(0.26), w - Inches(0.68), head,
              color=accent, size=Pt(21), align=PP_ALIGN.LEFT, bold=True)
        _, tf = textbox(s, x + Inches(0.34), cy + Inches(0.7), w - Inches(0.68), Inches(0.34))
        write(tf, sub, size=SZ_BODY, color=TEXT, space_after=0)
        y = cy + Inches(1.14)
        for q in qs:
            _, tf = textbox(s, x + Inches(0.34), y, w - Inches(0.68), Inches(0.32))
            write(tf, "· " + q, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
            y += Inches(0.38)
        plain_line(s, x + Inches(0.34), y + Inches(0.12), x + w - Inches(0.34),
                   y + Inches(0.12), color=STROKE)
        y += Inches(0.3)
        for m, d in metrics:
            _, tf = textbox(s, x + Inches(0.34), y, w - Inches(0.68), Inches(0.28))
            write(tf, m, size=SZ_BODY_SM, color=accent, bold=True, space_after=0)
            _, tf = textbox(s, x + Inches(0.34), y + Inches(0.26), w - Inches(0.68), Inches(0.28))
            write(tf, d, size=Pt(10.5), color=TEXT_MUTE, space_after=0)
            y += Inches(0.6)

    _, tf = textbox(s, M_L, BODY_Y + Inches(4.46), CONTENT_W, Inches(0.4))
    write(tf, "Ten hand-written tasks with expected answers beat zero automated ones.",
          size=SZ_BODY, color=CYAN, bold=True, space_after=0)

    notes(s, """
THE FRAMEWORK (5 min) — the slide to photograph in this section.

Outcome tells you *whether* to ship. Trajectory tells you *what to fix* and what it
will cost you. Teams that only measure outcome ship something that works and costs
forty cents a call, and they find out in the invoice.

The bottom line is the instruction: ten tasks in a Python list, today, before any
prompt tuning. Notebook 02 hands them exactly that, with an `evaluate()` function they
reuse in weeks 11 to 13.
""")


def s51_llm_judge(deck):
    s = deck.slide()
    title(s, "LLM as a judge", eyebrow_text="Scoring what you can't regex",
          accent=VIOLET)
    subtitle(s, "A second model grades the first against a rubric you wrote.")

    xs, w = cols(2, gap=Inches(0.44))

    label(s, xs[0], BODY_Y + Inches(0.18), w, "THE PATTERN", color=TEXT_MUTE,
          size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    code_block(s, xs[0], BODY_Y + Inches(0.48), w, Inches(2.35), [
        "JUDGE = \"\"\"Score the answer 1-5 on:",
        "  1 factual support from the sources",
        "  2 completeness vs the question",
        "  3 follows the required format",
        "Return JSON: {score, reasoning, failures[]}",
        "Be strict. 5 means you found nothing wrong.\"\"\"",
        "",
        "verdict = judge(question, answer, sources)",
    ], size=Pt(10.5))

    rect(s, xs[0], BODY_Y + Inches(3.0), w, Inches(1.3), fill=PANEL_HI, line=VIOLET)
    _, tf = textbox(s, xs[0] + Inches(0.28), BODY_Y + Inches(3.22), w - Inches(0.56),
                    Inches(1.0))
    write(tf, ["Ask for the reasoning before the score, and for structured output. A "
               "bare number is unauditable — and you will need to argue with it."],
          size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)

    label(s, xs[1], BODY_Y + Inches(0.18), w, "WHERE JUDGES LIE, AND THE FIX",
          color=TEXT_MUTE, size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    y = BODY_Y + Inches(0.48)
    for bias, fix in [
        ("Position bias — prefers whichever answer came first.",
         "Run both orders, average. Cheap, and it works."),
        ("Verbosity bias — scores longer answers higher regardless of content.",
         "Put length limits in the rubric; penalise padding explicitly."),
        ("Self-preference — models favour their own style of output.",
         "Judge with a different model family than the one being judged."),
        ("Score compression — everything comes back a 4.",
         "Force a rubric with concrete anchors per level, not adjectives."),
    ]:
        rect(s, xs[1], y, w, Inches(0.92), fill=PANEL, line=STROKE)
        _, tf = textbox(s, xs[1] + Inches(0.26), y + Inches(0.13), w - Inches(0.52), Inches(0.4))
        write(tf, bias, size=Pt(11), color=CORAL, bold=True, space_after=0)
        _, tf = textbox(s, xs[1] + Inches(0.26), y + Inches(0.52), w - Inches(0.52), Inches(0.34))
        write(tf, fix, size=Pt(11), color=TEXT_DIM, space_after=0)
        y += Inches(0.98)

    _, tf = textbox(s, M_L, y + Inches(0.06), CONTENT_W, Inches(0.4))
    write(tf, "Calibrate before you trust it: grade thirty examples by hand first.",
          size=SZ_BODY, color=VIOLET, bold=True, space_after=0)

    notes(s, """
JUDGES (6 min). Motivate it first: "was this research summary any good" has no regex.
Either a human reads every run, or a model does the first pass.

Position bias is the one to demo — notebook 02 does exactly this: same two answers,
swapped order, verdict flips. It is a thirty-second cell and it permanently changes
how much they trust a judge.

The calibration line is the professional habit. An uncalibrated judge is a random
number generator with good manners.
""")


def s52_hitl(deck):
    s = deck.slide()
    title(s, "Human in the loop", eyebrow_text="Four gates", accent=MINT)
    subtitle(s, "Not “a human watches”. Four specific interventions, placed deliberately.")

    xs, w = cols(4, gap=Inches(0.26))
    gates = [
        ("Approve", CYAN, "Agent pauses, human says go.",
         "Before anything irreversible: send, deploy, delete, pay."),
        ("Edit", VIOLET, "Human amends the draft, agent continues.",
         "Drafts, plans, PRs — where the shape is right but details are off."),
        ("Escalate", AMBER, "Agent hands over and stops.",
         "Low confidence, repeated failure, or a case outside its scope."),
        ("Abstain", CORAL, "Agent declines to act at all.",
         "Missing data, ambiguous goal. Better an empty answer than a wrong action."),
    ]
    y = BODY_Y + Inches(0.42)
    for x, (name, accent, what, when) in zip(xs, gates):
        rect(s, x, y, w, Inches(2.4), fill=PANEL, line=STROKE)
        b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, Pt(3))
        _fill(b, accent)
        _line(b, None)
        b.shadow.inherit = False
        _, tf = textbox(s, x + Inches(0.24), y + Inches(0.28), w - Inches(0.48), Inches(0.34))
        write(tf, name, size=Pt(17), color=accent, bold=True, space_after=0)
        _, tf = textbox(s, x + Inches(0.24), y + Inches(0.74), w - Inches(0.48), Inches(0.5))
        write(tf, what, size=SZ_BODY_SM, color=TEXT, space_after=0)
        _, tf = textbox(s, x + Inches(0.24), y + Inches(1.36), w - Inches(0.48), Inches(0.9))
        write(tf, when, size=Pt(10.5), color=TEXT_DIM, space_after=0)

    fy = y + Inches(2.7)
    rect(s, M_L, fy, CONTENT_W, Inches(1.3), fill=BG_DEEP, line=MINT)
    label(s, M_L + Inches(0.32), fy + Inches(0.2), Inches(8), "WHERE TO PUT THEM",
          color=MINT, size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    _, tf = textbox(s, M_L + Inches(0.32), fy + Inches(0.52), CONTENT_W - Inches(0.64),
                    Inches(0.7))
    write(tf, ["Gate on irreversibility, not on importance. Reading a database a "
               "thousand times is fine ungated; sending one email is not. Every gate "
               "costs latency and goodwill — so buy them where an undo button does not exist."],
          size=SZ_BODY, color=TEXT_DIM, space_after=0)

    notes(s, """
HITL (5 min). The four named gates stop this being a platitude. Most people only ever
implement "approve" and then wonder why their agent is annoying to use.

"Gate on irreversibility, not importance" is the takeaway line. Give the pair: a
thousand database reads, ungated, fine. One outbound email, gated, always.

Abstain is the one engineers forget and the one that saves you. An agent that says "I
could not determine this" is more valuable than one that always produces something.

Callback: cell 8 of the notebook is an approve gate, ten lines long.
""")


def s53_tracing(deck):
    s = deck.slide()
    title(s, "You cannot fix what you cannot replay",
          eyebrow_text="Observability", accent=CYAN)
    subtitle(s, "Log the trajectory, not just the answer. Every serious agent team learns this twice.")

    xs, w = cols(2, gap=Inches(0.5))

    label(s, xs[0], BODY_Y + Inches(0.16), w, "LOG PER STEP", color=TEXT_MUTE,
          size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    y = BODY_Y + Inches(0.5)
    for k, v in [("step", "index, and the parent run id"),
                 ("model call", "model, prompt tokens, completion tokens, latency"),
                 ("tool call", "name, arguments, duration, success or error"),
                 ("observation", "what came back — truncated, but kept"),
                 ("decision", "why it stopped, or why it looped again"),
                 ("cost", "running total, per step and per run")]:
        _, tf = textbox(s, xs[0] + Inches(0.02), y, Inches(1.5), Inches(0.3))
        write(tf, k, size=SZ_BODY_SM, color=CYAN, bold=True, font=FONT_MONO, space_after=0)
        _, tf = textbox(s, xs[0] + Inches(1.66), y, w - Inches(1.7), Inches(0.34))
        write(tf, v, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
        y += Inches(0.52)

    label(s, xs[1], BODY_Y + Inches(0.16), w, "WHAT IT BUYS YOU", color=TEXT_MUTE,
          size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    bullets(s, xs[1] + Inches(0.04), BODY_Y + Inches(0.5), w - Inches(0.1), [
        "A bug report becomes a replayable trace, not “it was weird yesterday”.",
        "Cost regressions show up as step-count regressions, days earlier.",
        "Trajectory evaluation has something to evaluate.",
        "You can answer “why did it do that?” — which you will be asked, by someone senior.",
    ], accent=CYAN, size=SZ_BODY_SM, step=Inches(0.78))

    rect(s, xs[1], BODY_Y + Inches(3.6), w, Inches(0.78), fill=BG_DEEP, line=CYAN_DEEP)
    _, tf = textbox(s, xs[1] + Inches(0.26), BODY_Y + Inches(3.78), w - Inches(0.52),
                    Inches(0.5))
    write(tf, "Today: a print statement. Week 11: the Agents SDK gives you this for free.",
          size=SZ_BODY_SM, color=CYAN, space_after=0)

    notes(s, """
OBSERVABILITY (3 min). Keep it brisk — it is a setup for week 11 more than a topic in
its own right.

The honest version: a print statement in the loop, today, beats a tracing platform you
will integrate next quarter. Cell 7 of the notebook is that print statement.

Tell them week 11's SDK gives tracing out of the box, and that they will appreciate it
precisely because they hand-rolled it today.
""")


def s54_best_practices(deck):
    s = deck.slide()
    title(s, "The checklist", eyebrow_text="Best practices · photograph this",
          accent=MINT)

    groups = [
        ("Design", CYAN, ["Start at the lowest rung on the ladder that works.",
                          "Few tools, sharply named, one job each.",
                          "Write the stopping condition into the system prompt.",
                          "Structured output, so downstream code can parse it."]),
        ("Run", VIOLET, ["Cap steps. Cap spend. Both, always.",
                         "Validate tool arguments before you execute them.",
                         "Shape and truncate tool output in your code.",
                         "Scoped credentials — the agent gets its own, narrow ones."]),
        ("Verify", AMBER, ["Ten eval tasks before any prompt tuning.",
                           "Measure outcome and trajectory separately.",
                           "Calibrate the judge against thirty human grades.",
                           "Trace every run; keep the traces."]),
        ("Ship", MINT, ["Dry-run mode by default for anything that writes.",
                        "Human gate on every irreversible action.",
                        "Model id in config, never in code.",
                        "Let it open the PR. Don't let it merge the PR."]),
    ]
    xs, w = cols(4, gap=Inches(0.26))
    y = BODY_Y + Inches(0.1)
    for x, (name, accent, items) in zip(xs, groups):
        rect(s, x, y, w, Inches(4.4), fill=PANEL, line=STROKE)
        b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, Pt(3))
        _fill(b, accent)
        _line(b, None)
        b.shadow.inherit = False
        _, tf = textbox(s, x + Inches(0.24), y + Inches(0.28), w - Inches(0.48), Inches(0.34))
        write(tf, name, size=Pt(17), color=accent, bold=True, space_after=0)
        yy = y + Inches(0.8)
        for it in items:
            _, tf = textbox(s, x + Inches(0.24), yy, Inches(0.24), Inches(0.3))
            write(tf, "✓", size=Pt(11), color=accent, bold=True, space_after=0)
            _, tf = textbox(s, x + Inches(0.54), yy - Inches(0.02), w - Inches(0.8), Inches(0.86))
            write(tf, it, size=Pt(11), color=TEXT_DIM, space_after=0)
            yy += Inches(0.88)

    notes(s, """
CHECKLIST (4 min). Do not read sixteen bullets. Pick one per column and say why it is
there:

Design — "few tools, sharply named" is the one that fixes the most bugs.
Run — "cap steps, cap spend" is the one that saves the most money.
Verify — "ten eval tasks before any prompt tuning" is the one nobody does.
Ship — "let it open the PR, don't let it merge it" is the one they'll repeat to their team.

Then tell them to photograph it and move to the close.
""")


# ========================================================== 08 CLOSE

def s55_recap(deck):
    s = deck.slide()
    title(s, "What you can now do", eyebrow_text="Session 1 · recap")

    xs, w = cols(2, gap=Inches(0.5))
    rect(s, xs[0], BODY_Y + Inches(0.1), w, Inches(4.1), fill=PANEL, line=STROKE)
    label(s, xs[0] + Inches(0.34), BODY_Y + Inches(0.36), w - Inches(0.68),
          "Today", color=MINT, size=Pt(19), align=PP_ALIGN.LEFT, bold=True)
    bullets(s, xs[0] + Inches(0.38), BODY_Y + Inches(0.92), w - Inches(0.76), [
        "Place any system on the LLM / RAG / agent spectrum — and argue for the "
        "cheapest one that works.",
        "Name the four pillars and the loop underneath them.",
        "Write a tool schema and a forty-line agent loop with no framework.",
        "Pick a rung on the autonomy ladder on purpose.",
        "Say how you would measure it, and where the human gate goes.",
    ], accent=MINT, size=SZ_BODY_SM, step=Inches(0.66))

    rect(s, xs[1], BODY_Y + Inches(0.1), w, Inches(4.1), fill=PANEL_HI, line=STROKE_HI)
    label(s, xs[1] + Inches(0.34), BODY_Y + Inches(0.36), w - Inches(0.68),
          "Before tomorrow", color=CYAN, size=Pt(19), align=PP_ALIGN.LEFT, bold=True)
    bullets(s, xs[1] + Inches(0.38), BODY_Y + Inches(0.92), w - Inches(0.76), [
        "Re-run notebook 01 end to end on your own machine.",
        "Add one tool of your own — anything with an API you already have a key for.",
        "Deliberately write a bad description for it, then a good one. Watch the "
        "difference.",
        "Install Node (for the MCP Inspector) and have Python 3.10+ ready.",
        "Optional: skim notebook 02 and add two tasks to the eval set.",
    ], accent=CYAN, size=SZ_BODY_SM, step=Inches(0.66))

    notes(s, """
RECAP (2 min). Read the left column as a list of things they can now do, not things
they were told. The difference in the room is noticeable.

The homework that actually matters is bullet three on the right — it takes ten minutes
and it teaches more about tool design than any slide here.
""")


def s56_tomorrow(deck):
    s = deck.slide()
    title(s, "Tomorrow: you stop rewriting tools", eyebrow_text="Session 2 · MCP",
          accent=VIOLET)

    xs, w = cols(2, gap=Inches(0.5))

    rect(s, xs[0], BODY_Y + Inches(0.2), w, Inches(3.7), fill=PANEL, line=CORAL)
    label(s, xs[0] + Inches(0.34), BODY_Y + Inches(0.46), w - Inches(0.68),
          "The problem you just lived", color=CORAL, size=Pt(18), align=PP_ALIGN.LEFT,
          bold=True)
    bullets(s, xs[0] + Inches(0.38), BODY_Y + Inches(1.0), w - Inches(0.76), [
        "You hand-wrote a JSON schema for every tool.",
        "That schema only works with the OpenAI SDK, in this notebook.",
        "Week 11 rewrites it for the Agents SDK. Week 12 rewrites it for LangChain.",
        "Your teammate writes the same search tool again, in their app.",
    ], accent=CORAL, size=SZ_BODY_SM, step=Inches(0.62))

    rect(s, xs[1], BODY_Y + Inches(0.2), w, Inches(3.7), fill=PANEL_HI, line=VIOLET,
         line_pt=1.4)
    label(s, xs[1] + Inches(0.34), BODY_Y + Inches(0.46), w - Inches(0.68),
          "What MCP does about it", color=VIOLET, size=Pt(18), align=PP_ALIGN.LEFT,
          bold=True)
    bullets(s, xs[1] + Inches(0.38), BODY_Y + Inches(1.0), w - Inches(0.76), [
        "Write the tool once, behind a standard protocol.",
        "Any MCP-speaking app discovers it — Claude Desktop, Cursor, your own loop.",
        "M apps × N tools stops being M×N integrations and becomes M+N.",
        "We build one with FastMCP and drive it from today's exact loop.",
    ], accent=VIOLET, size=SZ_BODY_SM, step=Inches(0.62))

    _, tf = textbox(s, M_L, BODY_Y + Inches(4.16), CONTENT_W, Inches(0.4))
    write(tf, "Same loop. Same four pillars. The only change is where the tool list "
              "comes from.",
          size=SZ_BODY, color=CYAN, bold=True, space_after=0)

    notes(s, """
TEASER (2 min). Do not teach MCP here. The job of this slide is to make the left
column feel like a problem they personally have, so tomorrow opens with relief rather
than a new acronym.

The closing line is the thesis of the whole of session 2 — say it and stop.
""")


def s57_qna(deck):
    s = deck.slide(bg=BG_DEEP, chrome=False)
    _, tf = textbox(s, M_L, Inches(2.7), Inches(10.5), Inches(1.2))
    write(tf, "Questions", size=Pt(52), color=TEXT, bold=True, space_after=0)

    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, M_L, Inches(4.0), Inches(1.6), Pt(3))
    _fill(bar, CYAN)
    _line(bar, None)
    bar.shadow.inherit = False

    _, tf = textbox(s, M_L, Inches(4.34), Inches(9.6), Inches(1.4))
    write(tf, ["Thirty minutes. Bring the ones that start with “but what if…”.",
               "Notebook 01 and 02 are in the repo — run them tonight, break them, "
               "bring what broke."],
          size=SZ_SUB, color=TEXT_DIM, space_after=Pt(8))

    xs, w = cols(3, gap=Inches(0.3))
    for x, q in zip(xs, [
        "“How much does one agent run actually cost?”",
        "“How do I stop it doing something stupid?”",
        "“When is an agent the wrong answer?”",
    ]):
        rect(s, x, Inches(5.75), w, Inches(0.82), fill=PANEL, line=STROKE)
        _, tf = textbox(s, x + Inches(0.24), Inches(5.95), w - Inches(0.48), Inches(0.5))
        write(tf, q, size=SZ_BODY_SM, color=TEXT_MUTE, italic=True, space_after=0)

    notes(s, """
Q&A (30 min). The three cards are seeds — use them if the room goes quiet.

Costs: give a real order of magnitude from the notebook run. Cents per run for the
simple loop, and explain what makes it grow (steps × context size).

Prepared answers worth having ready: "can an agent replace our support team" (no —
pattern 2 can take the first 40% of tickets), "which framework should we use" (the
next three weeks answer this; the loop is the same underneath all of them), and "is
this secure" (that is the last section of tomorrow).
""")
