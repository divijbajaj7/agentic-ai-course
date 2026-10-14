"""Slides 1-32: open, what is an agent, anatomy, proof, agentic patterns."""

from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Inches, Pt

from theme import (
    AMBER, BG, BG_DEEP, CORAL, CYAN, CYAN_DEEP, MINT, PANEL, PANEL_HI, STROKE,
    STROKE_HI, TEXT, TEXT_DIM, TEXT_MUTE, VIOLET,
    BODY_Y, CONTENT_W, FONT, FONT_MONO, H, M_L, M_R, W,
    SZ_BIGNUM, SZ_BODY, SZ_BODY_SM, SZ_DIVIDER, SZ_EYEBROW, SZ_HERO, SZ_LABEL,
    SZ_SUB, SZ_TITLE,
    arrow, bignum, card, code_block, eyebrow, pill, rect, subtitle, textbox,
    title, write, notes, _fill, _line,
)

ASSETS = None  # set by build_deck


def cols(n, gap=Inches(0.32)):
    """Left x and width for an n-column grid across the content area."""
    w = int((CONTENT_W - gap * (n - 1)) / n)
    return [M_L + i * (w + gap) for i in range(n)], w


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


# ------------------------------------------------------------------ 00 OPEN

def s01_title(deck):
    s = deck.slide(bg=BG_DEEP, chrome=False)

    # faint decorative grid of dots, top-right
    for r in range(4):
        for c in range(9):
            d = s.shapes.add_shape(
                MSO_SHAPE.OVAL,
                Inches(8.9) + c * Inches(0.42),
                Inches(0.75) + r * Inches(0.42),
                Pt(5), Pt(5),
            )
            _fill(d, CYAN if (r + c) % 5 == 0 else STROKE_HI)
            _line(d, None)
            d.shadow.inherit = False

    eyebrow(s, M_L, Inches(2.35), "Thinklytics AI  ·  Session 1", color=CYAN)

    _, tf = textbox(s, M_L, Inches(2.78), Inches(10.6), Inches(2.0))
    write(tf, ["AI Agents for Engineers",
               ("From Concepts to a Working Crew", {"color": TEXT_DIM})],
          size=SZ_HERO, color=TEXT, bold=True, space_after=Pt(2), line_spacing=1.06)

    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, M_L, Inches(5.08), Inches(1.6), Pt(3))
    _fill(bar, CYAN)
    _line(bar, None)
    bar.shadow.inherit = False

    _, tf = textbox(s, M_L, Inches(5.42), Inches(9.5), Inches(0.9))
    write(tf, ["Two hours. Concepts, patterns, and a multi-agent crew built live.",
               "Divij Bajaj  ·  Thinklytics AI"],
          size=SZ_SUB, color=TEXT_DIM, space_after=Pt(6))

    notes(s, """
OPEN (2 min). Set the frame before anything else: by the end of this session you will
have seen an agent crew go from empty folder to running code, on screen, with the
failures included. Nothing here is a recorded demo.

Ask the room two questions to calibrate: who has shipped something with an LLM API,
and who has run a multi-agent framework. That tells you how fast to move through
section 01.
""")


def s02_presenter(deck):
    s = deck.slide()
    title(s, "Who's walking you through this", eyebrow_text="Introductions")

    photo = ASSETS / "divij_portrait.png"
    pic = s.shapes.add_picture(str(photo), M_L, BODY_Y + Inches(0.12),
                               height=Inches(3.55))
    frame = rect(s, pic.left - Inches(0.08), pic.top - Inches(0.08),
                 pic.width + Inches(0.16), pic.height + Inches(0.16),
                 fill=None, line=STROKE_HI)
    frame._element.getparent().remove(frame._element)
    s.shapes._spTree.insert(2, frame._element)

    x = M_L + pic.width + Inches(0.66)
    w = W - M_R - x

    _, tf = textbox(s, x, BODY_Y + Inches(0.14), w, Inches(0.6))
    write(tf, "Divij Bajaj", size=Pt(30), color=TEXT, bold=True, space_after=Pt(4))
    _, tf = textbox(s, x, BODY_Y + Inches(0.74), w, Inches(0.4))
    write(tf, "Data & Applied Scientist II, Microsoft", size=SZ_SUB, color=CYAN,
          space_after=0)

    rows = [
        ("Now", "Building and shipping AI systems at Microsoft — M365 Copilot for anomaly detection."),
        ("Before", "VMware: built DIVA, a brand-customisable voice assistant on Raspberry Pi."),
        ("Trained", "MS Data Science, Symbiosis — Gold Medal among 220+. MTech AI & ML, Univ. of Hyderabad."),
        ("Also", "Published on information retrieval. Founded Edu.AI and SoloPreneurs."),
    ]
    y = BODY_Y + Inches(1.38)
    for label, body in rows:
        card(s, x, y, w, Inches(0.78), label, body, accent=CYAN,
             body_size=SZ_BODY_SM, pad=Inches(0.18))
        y += Inches(0.86)

    notes(s, """
INTRO (2 min). Keep it short — credibility, not autobiography. The one line that
matters: everything in this deck is something I have had to make work in production,
not something I read about.

The Copilot anomaly-detection work is the useful anchor. It is exactly the shape of
problem we will solve with a crew later: noisy signal, needs triage, needs evidence,
needs a human-readable write-up.
""")


def s03_shipped(deck):
    s = deck.slide()
    title(s, "Why this session exists", eyebrow_text="Introductions")
    subtitle(s, "Most agent content stops at the demo. The interesting part starts after it.")

    xs, w = cols(3)
    items = [
        (CYAN, "The gap I keep seeing",
         ["Teams can get a single LLM call working in an afternoon.",
          "Then they try to give it tools and autonomy, and it quietly falls apart in "
          "ways the tutorials never mention."]),
        (VIOLET, "What actually breaks",
         ["Agents that loop. Agents that hallucinate a tool call. Crews where agent "
          "three ignores what agent two produced.",
          "All fixable — but only if you know the failure modes going in."]),
        (MINT, "What you leave with",
         ["A working mental model of the five agentic patterns, a running CrewAI crew, "
          "and an honest read on where Cursor and Claude Code each stop being useful."]),
    ]
    for x, (accent, label, body) in zip(xs, items):
        card(s, x, BODY_Y + Inches(0.36), w, Inches(3.5), label, body,
             accent=accent, body_size=SZ_BODY, pad=Inches(0.28))

    notes(s, """
FRAMING (2 min). This is the promise slide — say it plainly and then move.

The middle card is the one to dwell on. Ask if anyone has had an agent loop on them
or burn tokens overnight. Someone always has, and it buys attention for section 04.
""")


def s04_agenda(deck):
    s = deck.slide()
    title(s, "Run of show", eyebrow_text="Two hours")

    rows = [
        ("00:00", "20 min", "What an agent actually is", "Agents vs LLMs, the four capabilities, goals vs instructions", CYAN),
        ("00:20", "20 min", "Anatomy of an agent", "Model, planning, tools, memory, execution — and how they compose", VIOLET),
        ("00:40", "10 min", "Proof this is real", "Job posts for agents, SF billboards, SWE-Bench — plus the honest limits", AMBER),
        ("00:50", "20 min", "The five agentic patterns", "Responder → Router → Tool calling → Multi-agent → Autonomous", MINT),
        ("01:10", "35 min", "CrewAI, live: the X case study", "Design a crew, build it on screen, watch it succeed and fail", CYAN),
        ("01:45", "10 min", "Cursor and Claude Code", "Which one, when, and what each refuses to do well", VIOLET),
        ("01:55", "5 min",  "Guardrails and next steps", "What to run yourself this week", CYAN),
    ]
    y = BODY_Y + Inches(0.02)
    h = Inches(0.62)
    for t, dur, head, sub, accent in rows:
        rect(s, M_L, y, CONTENT_W, h, fill=PANEL, line=STROKE)
        _, tf = textbox(s, M_L + Inches(0.26), y + Inches(0.17), Inches(0.75), Inches(0.3))
        write(tf, t, size=SZ_BODY_SM, color=accent, bold=True, font=FONT_MONO, space_after=0)
        _, tf = textbox(s, M_L + Inches(1.08), y + Inches(0.17), Inches(0.75), Inches(0.3))
        write(tf, dur, size=SZ_BODY_SM, color=TEXT_MUTE, space_after=0)
        _, tf = textbox(s, M_L + Inches(1.95), y + Inches(0.16), Inches(3.5), Inches(0.32))
        write(tf, head, size=SZ_BODY, color=TEXT, bold=True, space_after=0)
        _, tf = textbox(s, M_L + Inches(5.6), y + Inches(0.18), Inches(6.0), Inches(0.32))
        write(tf, sub, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
        y += h + Inches(0.08)

    notes(s, """
AGENDA (1 min). Point at 01:10 and say that is the centre of gravity — everything
before it exists to make the demo legible.

If you are running behind at the break point, cut section 02's pillar slides down to
the composite example (slide 21) rather than trimming demo time.
""")


def s05_is_isnot(deck):
    s = deck.slide()
    title(s, "What this is — and what it isn't")

    xs, w = cols(2, gap=Inches(0.5))
    yes = ["Applied and hands-on. Code on screen, not slides about code.",
           "Tools you can use on Monday — CrewAI, Cursor, Claude Code.",
           "The bridge from 'I understand agents' to 'I shipped one'.",
           "Honest about failure modes, cost and where humans stay in the loop."]
    no = ["Not an ML theory deep-dive. No loss functions, no proofs.",
          "Not a framework beauty contest. CrewAI is a vehicle, not a verdict.",
          "Not a claim that agents replace engineers. They change what the job is.",
          "Not one-size-fits-all. Your domain will break some of this."]

    for x, (head, items, accent, mark) in zip(xs, [
        ("What this session is", yes, MINT, "✓"),
        ("What it is not", no, CORAL, "✕"),
    ]):
        rect(s, x, BODY_Y, w, Inches(3.9), fill=PANEL, line=STROKE)
        _, tf = textbox(s, x + Inches(0.34), BODY_Y + Inches(0.3), w - Inches(0.68), Inches(0.4))
        write(tf, head, size=Pt(19), color=accent, bold=True, space_after=0)
        y = BODY_Y + Inches(0.95)
        for it in items:
            _, tf = textbox(s, x + Inches(0.34), y, Inches(0.3), Inches(0.3))
            write(tf, mark, size=SZ_BODY, color=accent, bold=True, space_after=0)
            _, tf = textbox(s, x + Inches(0.72), y - Inches(0.02), w - Inches(1.06), Inches(0.72))
            write(tf, it, size=SZ_BODY, color=TEXT_DIM, space_after=0)
            y += Inches(0.72)

    notes(s, """
EXPECTATIONS (2 min). The right column matters more than the left — it stops the two
questions that derail sessions like this: "why not LangGraph" and "so are we all out
of a job".

Answer both pre-emptively in one line each and promise to come back to the second in
section 03.
""")


# ---------------------------------------------------- 01 WHAT IS AN AGENT

def s06_div1(deck):
    divider(deck, "01", "Section one · 20 minutes", "What an agent actually is",
            "Strip away the marketing and there is a precise, useful definition underneath.",
            accent=CYAN)
    notes(deck.prs.slides[-1], """
TRANSITION. "Agent" has been stretched to mean anything with an LLM in it. For the
next twenty minutes we use one definition, and everything later hangs off it.
""")


def s07_definition(deck):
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

    items = [
        ("Powered by an LLM, but not equal to one",
         "The model supplies judgement. The agent supplies loop, tools and state."),
        ("Non-deterministic by design",
         "The same goal can be reached two different ways. Plan for that, don't fight it."),
        ("Bounded by what you let it touch",
         "Autonomy is a dial you set, not a property the model has."),
    ]
    y = BODY_Y
    for label, body in items:
        card(s, xs[1], y, w, Inches(1.22), label, body, accent=CYAN,
             body_size=SZ_BODY, pad=Inches(0.26))
        y += Inches(1.34)

    notes(s, """
CORE (3 min). Land the definition word for word — it is referenced on eight later
slides.

The line that usually clicks: "you stop writing the steps and start writing the
success criteria." Give the room a beat to sit with the discomfort of that, because
the non-determinism bullet is the thing engineers push back on hardest.
""")


def s08_goals(deck):
    s = deck.slide()
    title(s, "Instructions vs goals", eyebrow_text="The key difference")

    xs, w = cols(2, gap=Inches(0.5))

    rect(s, xs[0], BODY_Y, w, Inches(4.05), fill=PANEL, line=STROKE)
    _, tf = textbox(s, xs[0] + Inches(0.32), BODY_Y + Inches(0.28), w - Inches(0.64), Inches(0.4))
    write(tf, "You write the steps", size=Pt(18), color=CORAL, bold=True, space_after=0)
    steps = ["Check John's calendar for Tuesday",
             "Check whether 3pm is free",
             "Send a calendar invite to John",
             "Attach a Zoom link",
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
    _, tf = textbox(s, xs[1] + Inches(0.32), BODY_Y + Inches(0.28), w - Inches(0.64), Inches(0.4))
    write(tf, "You write the outcome", size=Pt(18), color=MINT, bold=True, space_after=0)

    quote = rect(s, xs[1] + Inches(0.32), BODY_Y + Inches(0.86), w - Inches(0.64),
                 Inches(0.86), fill=BG_DEEP, line=CYAN_DEEP)
    _, tf = textbox(s, xs[1] + Inches(0.56), BODY_Y + Inches(1.06), w - Inches(1.12), Inches(0.6))
    write(tf, "“Book time with John whenever we're both free this month.”",
          size=SZ_BODY, color=CYAN, italic=True, space_after=0)

    _, tf = textbox(s, xs[1] + Inches(0.32), BODY_Y + Inches(1.94), w - Inches(0.64), Inches(0.3))
    write(tf, "The agent works out the rest", size=SZ_LABEL, color=TEXT_MUTE,
          bold=True, space_after=0)
    y = BODY_Y + Inches(2.34)
    for st in ["Read both calendars",
               "Find genuine mutual availability",
               "Infer a sensible duration",
               "Send the invite, fully formed"]:
        d = s.shapes.add_shape(MSO_SHAPE.OVAL, xs[1] + Inches(0.38), y + Inches(0.09),
                               Pt(5), Pt(5))
        _fill(d, MINT)
        _line(d, None)
        d.shadow.inherit = False
        _, tf = textbox(s, xs[1] + Inches(0.72), y - Inches(0.02), w - Inches(1.1), Inches(0.34))
        write(tf, st, size=SZ_BODY, color=TEXT_DIM, space_after=0)
        y += Inches(0.4)

    notes(s, """
CONTRAST (3 min). Read the left column out loud, all six steps, deliberately slowly.
The tedium is the argument.

Then the right. The point is not that the agent is smarter — it is that the
specification got shorter and more durable. When the requirement changes to "and put
it in the afternoon", the left column is a rewrite and the right column is six words.
""")


def s09_llm_vs_agent(deck):
    s = deck.slide()
    title(s, "Language model vs agent", eyebrow_text="Not the same thing")

    label_w = Inches(2.05)
    col_w = int((CONTENT_W - label_w - Inches(0.24)) / 2)
    x_llm = M_L + label_w + Inches(0.12)
    x_ag = x_llm + col_w + Inches(0.12)

    head_y = BODY_Y - Inches(0.06)
    for x, txt, colr in [(x_llm, "Language model", TEXT_DIM), (x_ag, "Agent", CYAN)]:
        _, tf = textbox(s, x + Inches(0.24), head_y, col_w - Inches(0.4), Inches(0.32))
        write(tf, txt.upper(), size=SZ_LABEL, color=colr, bold=True, space_after=0)

    rows = [
        ("Knowledge", "Frozen at the training cutoff", "Pulls live information when it needs it"),
        ("Interface", "Text in → text out", "Goal in → actions out"),
        ("Reach", "Cannot touch anything outside the prompt", "Browses, queries databases, calls your APIs"),
        ("When unsure", "Fills the gap with a plausible guess", "Goes and looks it up, then cites it"),
        ("Control flow", "One turn, then it stops", "Loops until the goal is met or a budget runs out"),
        ("In the wild", "Raw ChatGPT, raw Claude", "Claude Code, Cursor agent mode, a CrewAI crew"),
    ]
    y = BODY_Y + Inches(0.34)
    h = Inches(0.62)
    for label, a, b in rows:
        _, tf = textbox(s, M_L, y + Inches(0.16), label_w, Inches(0.34))
        write(tf, label, size=SZ_BODY, color=TEXT, bold=True, space_after=0)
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
TABLE (3 min). Don't read every row. Take "when unsure" and "control flow" — those
two are where the engineering lives.

"Loops until the goal is met or a budget runs out" is worth pausing on: the budget is
your job. No budget is how people wake up to a $400 bill.
""")


def s10_four_pillars(deck):
    s = deck.slide()
    title(s, "Four capabilities make something an agent", eyebrow_text="The test")
    subtitle(s, "Miss any one of these and you have a chatbot with extra steps.")

    xs, w = cols(4, gap=Inches(0.28))
    items = [
        ("01", "Planning", CYAN,
         "Turns a goal into an ordered set of tasks — without you supplying the order."),
        ("02", "Tool use", VIOLET,
         "Reaches outside itself: APIs, databases, the web, your file system."),
        ("03", "Memory", MINT,
         "Holds context across steps and carries knowledge in from outside."),
        ("04", "Execution", AMBER,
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

    notes(s, """
FRAMEWORK (2 min). This is the spine of the next section and the checklist you use to
audit any tool that calls itself an agent.

Run the test live on something the room knows — a Zapier zap has execution and no
planning; base ChatGPT has neither tools nor execution. Neither is an agent.
""")


def s11_planning(deck):
    s = deck.slide()
    title(s, "Planning, watched from the outside", eyebrow_text="Capability 01",
          accent=CYAN)

    inp = rect(s, M_L, BODY_Y, Inches(3.55), Inches(1.15), fill=BG_DEEP, line=CYAN_DEEP)
    _, tf = textbox(s, M_L + Inches(0.26), BODY_Y + Inches(0.22), Inches(3.05), Inches(0.3))
    write(tf, "YOU SAY", size=SZ_EYEBROW, color=TEXT_MUTE, bold=True, space_after=Pt(6))
    _, tf = textbox(s, M_L + Inches(0.26), BODY_Y + Inches(0.55), Inches(3.05), Inches(0.42))
    write(tf, "“Research our competitors.”", size=SZ_SUB, color=CYAN,
          italic=True, space_after=0)

    _, tf = textbox(s, M_L, BODY_Y + Inches(1.6), Inches(3.55), Inches(2.2))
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
    _, tf = textbox(s, x, BODY_Y - Inches(0.06), w, Inches(0.3))
    write(tf, "THE PLAN IT WROTE ITSELF", size=SZ_EYEBROW, color=TEXT_MUTE,
          bold=True, space_after=0)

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
too. That is precisely why the critic agent exists in the crew we build after the
break.
""")


def s12_tools_exec(deck):
    s = deck.slide()
    title(s, "Tools and execution", eyebrow_text="Capabilities 02 and 04",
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
        _, tf = textbox(s, x + Inches(0.32), BODY_Y + Inches(0.6), w - Inches(0.64), Inches(0.36))
        write(tf, head, size=Pt(18), color=accent, bold=True, space_after=0)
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
CAPABILITIES 02 + 04 (3 min). These two are merged on purpose — tools without
execution is just retrieval, and execution without tools is just text.

The right-hand footer is the sentence to say slowly. Everything in the security slide
at the end follows from it.
""")


def s13_promise_risk(deck):
    s = deck.slide()
    title(s, "The promise and the bill that comes with it", eyebrow_text="Both are true")

    xs, w = cols(2, gap=Inches(0.5))

    rect(s, xs[0], BODY_Y, w, Inches(3.9), fill=PANEL, line=STROKE)
    _, tf = textbox(s, xs[0] + Inches(0.34), BODY_Y + Inches(0.3), w - Inches(0.68), Inches(0.36))
    write(tf, "The promise", size=Pt(18), color=MINT, bold=True, space_after=0)
    y = BODY_Y + Inches(0.9)
    for t in ["Describe the outcome; the agent handles the path.",
              "Real leverage on the work you were never going to get to.",
              "Your time moves up the stack — from typing to deciding.",
              "The boring 60% of a task stops being your problem."]:
        _, tf = textbox(s, xs[0] + Inches(0.34), y, w - Inches(0.68), Inches(0.6))
        write(tf, t, size=SZ_BODY, color=TEXT_DIM, space_after=0)
        y += Inches(0.68)

    rect(s, xs[1], BODY_Y, w, Inches(3.9), fill=PANEL, line=STROKE)
    _, tf = textbox(s, xs[1] + Inches(0.34), BODY_Y + Inches(0.3), w - Inches(0.68), Inches(0.36))
    write(tf, "The bill", size=Pt(18), color=CORAL, bold=True, space_after=0)
    y = BODY_Y + Inches(0.9)
    for t in ["Decisions get made that nobody reviewed.",
              "A confident wrong step becomes four confident wrong steps.",
              "Cost is unbounded unless you bound it.",
              "“Achieve world peace” is a valid goal and a terrible one."]:
        _, tf = textbox(s, xs[1] + Inches(0.34), y, w - Inches(0.68), Inches(0.6))
        write(tf, t, size=SZ_BODY, color=TEXT_DIM, space_after=0)
        y += Inches(0.68)

    band = rect(s, M_L, BODY_Y + Inches(4.12), CONTENT_W, Inches(0.62),
                fill=BG_DEEP, line=CYAN_DEEP)
    _, tf = textbox(s, M_L + Inches(0.3), BODY_Y + Inches(4.3), CONTENT_W - Inches(0.6),
                    Inches(0.36))
    write(tf, "Human oversight is not a phase you graduate out of. It is part of the design.",
          size=SZ_BODY, color=CYAN, bold=True, space_after=0)

    notes(s, """
BALANCE (2 min). Refuse to pick a side here — the room contains both the person who
thinks this is magic and the person who thinks it is a toy.

"A confident wrong step becomes four confident wrong steps" is the single most useful
sentence in section 01. It is the reason we design crews with a critic.

Transition: so what supplies the judgement? The model.
""")


# ------------------------------------------------------------ 02 ANATOMY

def s14_div2(deck):
    divider(deck, "02", "Section two · 20 minutes", "Anatomy of an agent",
            "Brain, hands and memory — and what happens when you wire them together.",
            accent=VIOLET)
    notes(deck.prs.slides[-1], """
TRANSITION. We have the definition. Now open the box: what are the parts, and which
one do you actually choose?
""")


def s15_brain(deck):
    s = deck.slide()
    title(s, "The model is the brain — and only the brain",
          eyebrow_text="Anatomy", accent=VIOLET)

    y = BODY_Y + Inches(0.5)
    box_w = Inches(2.85)
    gap = Inches(0.62)
    parts = [
        ("Model", "Judgement, language,\nreasoning", VIOLET),
        ("Tools", "Reach into systems\nyou care about", CYAN),
        ("Loop + state", "Memory, retries,\nstopping conditions", MINT),
    ]
    x = M_L + Inches(0.35)
    centers = []
    for i, (name, body, accent) in enumerate(parts):
        rect(s, x, y, box_w, Inches(1.7), fill=PANEL, line=accent, line_pt=1.25)
        _, tf = textbox(s, x + Inches(0.26), y + Inches(0.3), box_w - Inches(0.52), Inches(0.36))
        write(tf, name, size=Pt(19), color=accent, bold=True, space_after=0)
        _, tf = textbox(s, x + Inches(0.26), y + Inches(0.82), box_w - Inches(0.52), Inches(0.7))
        write(tf, body.split("\n"), size=SZ_BODY_SM, color=TEXT_DIM, space_after=Pt(1))
        centers.append(x + box_w // 2)
        if i < 2:
            _, tf = textbox(s, x + box_w + Inches(0.14), y + Inches(0.68),
                            gap - Inches(0.28), Inches(0.4))
            write(tf, "+", size=Pt(24), color=TEXT_MUTE, bold=True,
                  align=PP_ALIGN.CENTER, space_after=0)
        x += box_w + gap

    eq_x = x + Inches(0.08)
    _, tf = textbox(s, eq_x - Inches(0.5), y + Inches(0.68), Inches(0.5), Inches(0.4))
    write(tf, "=", size=Pt(24), color=TEXT_MUTE, bold=True, align=PP_ALIGN.CENTER,
          space_after=0)
    rect(s, eq_x, y, Inches(1.85), Inches(1.7), fill=PANEL_HI, line=STROKE_HI)
    _, tf = textbox(s, eq_x + Inches(0.24), y + Inches(0.55), Inches(1.4), Inches(0.6))
    write(tf, "An agent", size=Pt(19), color=TEXT, bold=True, align=PP_ALIGN.CENTER,
          space_after=0)

    _, tf = textbox(s, M_L, BODY_Y + Inches(2.72), CONTENT_W, Inches(1.2))
    write(tf, [
        ("Swap the model and everything downstream changes — how good the plan is, how "
         "often a tool call is malformed, how much the run costs, how long you wait.",
         {"size": SZ_BODY, "color": TEXT_DIM, "space_after": Pt(10)}),
        ("It is the highest-leverage decision in the system, and the easiest one to "
         "revisit. Treat it as a config value, never as an assumption baked into code.",
         {"size": SZ_BODY, "color": TEXT_MUTE}),
    ])

    notes(s, """
ANATOMY (2 min). The equation is the takeaway. People say "agent" when they mean
"model" and then wonder why swapping GPT for Claude did not fix their broken loop.

Practical instruction: put the model id in config on day one. Every team that
hard-codes it regrets it within a month.
""")


def s16_model_choice(deck):
    s = deck.slide()
    title(s, "Picking the model for the job", eyebrow_text="Anatomy", accent=VIOLET)
    subtitle(s, "Not one model for the whole crew. Different agents, different budgets.")

    rows = [
        ("Hard reasoning, long horizons", "Claude Opus 5", "Planner and critic roles — where a wrong call is expensive", VIOLET),
        ("The everyday workhorse", "Claude Sonnet 5", "Most agents in most crews. Strong tool use at sane cost", CYAN),
        ("High volume, low stakes", "Claude Haiku 4.5", "Classification, extraction, routing — anything you run thousands of times", MINT),
        ("Multimodal input", "Gemini", "When the task genuinely starts from an image, video or PDF", AMBER),
        ("Self-hosted or cost-floored", "Llama", "Data cannot leave, or per-token economics dominate", TEXT_DIM),
    ]
    y = BODY_Y + Inches(0.42)
    h = Inches(0.72)
    for use, model, why, accent in rows:
        rect(s, M_L, y, CONTENT_W, h, fill=PANEL, line=STROKE)
        b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, M_L, y, Pt(3), h)
        _fill(b, accent)
        _line(b, None)
        b.shadow.inherit = False
        _, tf = textbox(s, M_L + Inches(0.3), y + Inches(0.22), Inches(3.5), Inches(0.34))
        write(tf, use, size=SZ_BODY, color=TEXT, bold=True, space_after=0)
        _, tf = textbox(s, M_L + Inches(4.0), y + Inches(0.22), Inches(2.5), Inches(0.34))
        write(tf, model, size=SZ_BODY, color=accent, bold=True, font=FONT_MONO, space_after=0)
        _, tf = textbox(s, M_L + Inches(6.7), y + Inches(0.23), Inches(5.0), Inches(0.34))
        write(tf, why, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
        y += h + Inches(0.1)

    _, tf = textbox(s, M_L, y + Inches(0.06), CONTENT_W, Inches(0.34))
    write(tf, "Start on the strongest model to prove the task is possible. Then cheapen "
              "it agent by agent until quality moves.",
          size=SZ_BODY_SM, color=TEXT_MUTE, italic=True, space_after=0)

    notes(s, """
CHOICE (3 min). The bottom line is the actionable one and it is counter-intuitive:
do not start cheap. If a task fails on the strongest model you have a task problem,
not a cost problem, and you will waste a day optimising the wrong thing.

In our crew after the break we deliberately mix tiers — the extractor runs on a small
model, the critic does not.
""")


def _pillar_slide(deck, num, name, accent, lead, blocks, footer_line):
    s = deck.slide()
    title(s, name, eyebrow_text=f"Capability {num}", accent=accent)
    subtitle(s, lead)

    xs, w = cols(len(blocks), gap=Inches(0.3))
    for x, (label, body) in zip(xs, blocks):
        card(s, x, BODY_Y + Inches(0.42), w, Inches(2.5), label, body,
             accent=accent, body_size=SZ_BODY_SM, pad=Inches(0.26))

    _, tf = textbox(s, M_L, BODY_Y + Inches(3.24), CONTENT_W, Inches(0.9))
    write(tf, footer_line, size=SZ_BODY, color=TEXT_DIM, space_after=0)
    return s


def s17_planning_deep(deck):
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
""")


def s18_tools_deep(deck):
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
PILLAR 02 (2 min). Tell the debugging story: an agent that kept calling search three
times in a row because the description said "search for information" instead of
"search the web for pages published in the last 30 days; returns titles and URLs".

Ask who has written a tool description longer than one line. That is the room's
homework.
""")


def s19_memory_deep(deck):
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
                                 "This is what stops the agent inventing your API."])],
        "Most 'the agent got dumber halfway through' complaints are a context problem, "
        "not a model problem. Watch what you are putting in the window, and prune it.")
    notes(s, """
PILLAR 03 (2 min). The footer is the practical one. Long runs degrade because the
window fills with tool output nobody needs any more.

Concrete fix to mention: summarise-and-drop. After each task, replace the raw tool
output with a two-line summary and keep going.
""")


def s20_exec_deep(deck):
    s = _pillar_slide(
        deck, "04", "Execution", AMBER,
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
        "“Let it open the PR, not merge it” generalises further than it looks. "
        "Almost every safe agent design is some version of that sentence.")
    notes(s, """
PILLAR 04 (2 min). End the pillar run on the PR line — it is the one people write
down.

If someone asks about full autonomy, be straight: it exists, it works in narrow
well-tested domains, and the blast radius is the thing you are actually choosing.
""")


def s21_composite(deck):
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
        ("Execution", AMBER, "Creates the accounts, sends the welcome mail, books the "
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

    band = rect(s, M_L, y + Inches(2.86), CONTENT_W, Inches(0.72), fill=BG_DEEP,
                line=CYAN_DEEP)
    _, tf = textbox(s, M_L + Inches(0.3), y + Inches(3.06), CONTENT_W - Inches(0.6),
                    Inches(0.4))
    write(tf, "One sentence in. Four capabilities firing. And exactly one place you "
              "want a human: before the accounts are actually created.",
          size=SZ_BODY, color=CYAN, space_after=0)

    notes(s, """
SYNTHESIS (3 min). This is the slide that ties section 02 together — walk it left to
right once, quickly.

Then ask the room where they would put the human gate. Most say "before account
creation", which is the right instinct, and it sets up the guardrails slide at the
end without you having to argue for it.
""")


# ------------------------------------------------------------- 03 PROOF

def s22_job_post(deck):
    s = deck.slide()
    title(s, "A job posting that excludes humans", eyebrow_text="03 · This is already happening",
          accent=AMBER)

    pic = s.shapes.add_picture(str(ASSETS / "job_ai_agents_only.png"),
                               M_L, BODY_Y + Inches(0.1), height=Inches(4.4))
    x = M_L + pic.width + Inches(0.7)
    w = W - M_R - x

    _, tf = textbox(s, x, BODY_Y + Inches(0.3), w, Inches(1.6))
    write(tf, [
        ("“Please apply only if you are an AI agent, or if you created an AI agent "
         "that can fill this job.”",
         {"size": Pt(21), "color": AMBER, "bold": True, "space_after": Pt(14),
          "line_spacing": 1.2}),
    ])

    y = BODY_Y + Inches(2.1)
    for label, body in [
        ("The role", "Research trending tech, then build, test and refine example apps "
                      "into a public repo — autonomously."),
        ("The pay", "$10K–$15K, remote contract. Priced like a contractor, not a script."),
        ("Why it matters", "The unit of hiring is shifting from a person to a capability. "
                           "Someone has to build and operate that capability."),
    ]:
        card(s, x, y, w, Inches(1.05), label, body, accent=AMBER,
             body_size=SZ_BODY_SM, pad=Inches(0.24))
        y += Inches(1.16)

    notes(s, """
PROOF 1 (2 min). Let the room read it before you say anything. The laugh is useful.

Then the serious read: the posting is not really hiring an agent, it is hiring whoever
can build one. That is the job this session is training for, and it is worth saying
out loud because it defuses the anxiety slide coming in three minutes.
""")


def s23_billboard(deck):
    s = deck.slide()
    title(s, "The pitch, on a billboard in San Francisco",
          eyebrow_text="03 · This is already happening", accent=AMBER)

    pic = s.shapes.add_picture(str(ASSETS / "billboard_artisan.png"),
                               M_L, BODY_Y + Inches(0.16), width=Inches(7.5))
    x = M_L + Inches(7.5) + Inches(0.6)
    w = W - M_R - x

    _, tf = textbox(s, x, BODY_Y + Inches(0.3), w, Inches(2.4))
    write(tf, [
        ("Whatever you think of the copy, note what is being sold.",
         {"size": Pt(18), "color": TEXT, "bold": True, "space_after": Pt(12),
          "line_spacing": 1.22}),
        ("Not a tool that helps a rep work faster. A named unit that does the role.",
         {"size": SZ_BODY, "color": TEXT_DIM, "space_after": Pt(10)}),
        ("That is the framing shift worth tracking — software sold as headcount rather "
         "than as a licence.",
         {"size": SZ_BODY, "color": TEXT_DIM, "space_after": Pt(10)}),
        ("The delivery is deliberately provocative. The underlying claim is a product "
         "category that did not exist three years ago.",
         {"size": SZ_BODY_SM, "color": TEXT_MUTE}),
    ])

    notes(s, """
PROOF 2 (1 min). Move fast here — it is a beat, not a section. Someone will mention
the typo on the billboard; enjoy it and move on.

The line to land: sold as headcount, not as a licence. That is a real and observable
shift in how this software is priced and pitched.
""")


def s24_swebench(deck):
    s = deck.slide()
    title(s, "Coding agents stopped being a demo", eyebrow_text="03 · This is already happening",
          accent=AMBER)
    subtitle(s, "An entire product category exists now for agents that work inside real codebases.")

    pic = s.shapes.add_picture(str(ASSETS / "swebench.png"), M_L,
                               BODY_Y + Inches(0.52), width=CONTENT_W)

    y = pic.top + pic.height + Inches(0.34)
    xs, w = cols(3)
    for x, (label, body, accent) in zip(xs, [
        ("Benchmarked on real bugs", "SWE-Bench draws from actual GitHub issues in "
                                     "real repositories, not toy exercises.", AMBER),
        ("The trajectory is the story", "Single-digit resolution rates a couple of "
                                        "years ago; a different conversation now.", CYAN),
        ("Still bounded", "Best on well-scoped changes in well-structured code. "
                          "Large legacy monoliths remain hard.", TEXT_DIM),
    ]):
        card(s, x, y, w, Inches(1.28), label, body, accent=accent,
             body_size=SZ_BODY_SM, pad=Inches(0.24))

    notes(s, """
PROOF 3 (2 min). Do not quote a precise benchmark number — they move monthly and
someone in the room will have a fresher one. Talk about the slope.

The third card keeps you honest and buys credibility for the Cursor and Claude Code
section later, where you will tell them exactly where each tool stops working.
""")


def s25_autonomy_truth(deck):
    s = deck.slide()
    title(s, "Partial autonomy, not full autonomy",
          eyebrow_text="03 · The honest read", accent=AMBER)

    xs, w = cols(2, gap=Inches(0.5))

    rect(s, xs[0], BODY_Y, w, Inches(4.15), fill=PANEL, line=STROKE)
    _, tf = textbox(s, xs[0] + Inches(0.34), BODY_Y + Inches(0.32), w - Inches(0.68), Inches(0.4))
    write(tf, "What is actually true today", size=Pt(18), color=TEXT, bold=True,
          space_after=0)
    y = BODY_Y + Inches(0.98)
    for t in ["Agents automate tasks. They do not yet own outcomes.",
              "Every serious deployment has a human in the loop somewhere.",
              "They are excellent at the well-specified middle of a problem, and poor "
              "at deciding which problem to solve.",
              "The failure mode is confidence, not incapability."]:
        d = s.shapes.add_shape(MSO_SHAPE.OVAL, xs[0] + Inches(0.36), y + Inches(0.1),
                               Pt(5), Pt(5))
        _fill(d, AMBER)
        _line(d, None)
        d.shadow.inherit = False
        _, tf = textbox(s, xs[0] + Inches(0.72), y - Inches(0.02), w - Inches(1.08), Inches(0.72))
        write(tf, t, size=SZ_BODY, color=TEXT_DIM, space_after=0)
        y += Inches(0.78)

    rect(s, xs[1], BODY_Y, w, Inches(4.15), fill=PANEL_HI, line=STROKE_HI)
    _, tf = textbox(s, xs[1] + Inches(0.34), BODY_Y + Inches(0.32), w - Inches(0.68), Inches(0.4))
    write(tf, "So what changes for you", size=Pt(18), color=MINT, bold=True, space_after=0)
    y = BODY_Y + Inches(0.98)
    for t in ["The work moves from writing steps to specifying outcomes and checking "
              "them.",
              "Reviewing agent output well becomes a real, learnable skill.",
              "New roles appear around the agents — orchestration, evals, guardrails.",
              "The people who compound fastest are the ones who use them daily and "
              "know where they lie."]:
        d = s.shapes.add_shape(MSO_SHAPE.OVAL, xs[1] + Inches(0.36), y + Inches(0.1),
                               Pt(5), Pt(5))
        _fill(d, MINT)
        _line(d, None)
        d.shadow.inherit = False
        _, tf = textbox(s, xs[1] + Inches(0.72), y - Inches(0.02), w - Inches(1.08), Inches(0.72))
        write(tf, t, size=SZ_BODY, color=TEXT_DIM, space_after=0)
        y += Inches(0.78)

    notes(s, """
THE HONEST READ (3 min). This slide replaces about eight slides of hype-and-panic in
the old deck. Deliver it calmly.

"The failure mode is confidence, not incapability" — say it, pause, move on. It is the
most useful sentence in this section and it sets up everything about critics and
review later.

Transition: if full autonomy is not the goal, the real question is how much autonomy,
and that is a spectrum with five named points on it.
""")


# ------------------------------------------------------- 04 AGENTIC PATTERNS

def s26_div4(deck):
    s = divider(deck, "04", "Section four · 20 minutes", "Five agentic patterns",
                "From “the human drives everything” to “the LLM writes and "
                "runs its own code”.", accent=MINT)

    x = W - M_R - Inches(4.5)
    rect(s, x, Inches(2.2), Inches(4.5), Inches(3.05), fill=PANEL, line=STROKE)
    _, tf = textbox(s, x + Inches(0.3), Inches(2.5), Inches(3.9), Inches(0.34))
    write(tf, "AI AGENT  vs  AGENTIC AI", size=SZ_LABEL, color=MINT, bold=True,
          space_after=0)
    _, tf = textbox(s, x + Inches(0.3), Inches(2.98), Inches(3.9), Inches(2.0))
    write(tf, [
        ("An AI agent is a thing — a specific entity you can point at and run.",
         {"size": SZ_BODY_SM, "color": TEXT_DIM, "space_after": Pt(12)}),
        ("Agentic AI is a property — how much agency a system exhibits, measured on a "
         "spectrum.", {"size": SZ_BODY_SM, "color": TEXT_DIM, "space_after": Pt(12)}),
        ("The five patterns that follow are that spectrum, from least to most.",
         {"size": SZ_BODY_SM, "color": TEXT_MUTE}),
    ])

    notes(s, """
TRANSITION + DISTINCTION (2 min). The agent-vs-agentic distinction sounds pedantic
until someone asks "is Cursor an agent?" — the honest answer is "it is agentic to
about level three", and that only parses if you have this slide.

Tell them the ladder is the one thing to photograph.
""")


def _pattern(deck, idx, name, control, human_does, llm_does, draw, image=None):
    s = deck.slide()
    title(s, name, eyebrow_text=f"Pattern {idx} of 5 · agentic patterns", accent=MINT)

    # autonomy meter
    mx = W - M_R - Inches(3.1)
    _, tf = textbox(s, mx, Inches(0.58), Inches(3.1), Inches(0.26))
    write(tf, "AUTONOMY", size=Pt(9), color=TEXT_MUTE, bold=True,
          align=PP_ALIGN.RIGHT, space_after=0)
    seg_w = Inches(0.5)
    for i in range(5):
        seg = s.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                                 mx + Inches(0.55) + i * (seg_w + Inches(0.06)),
                                 Inches(0.9), seg_w, Pt(6))
        _fill(seg, MINT if i < idx else STROKE)
        _line(seg, None)
        seg.shadow.inherit = False

    if image:
        pic = s.shapes.add_picture(str(ASSETS / image), 0, Inches(1.62),
                                   height=Inches(3.42))
        pic.left = int((W - pic.width) / 2)
    else:
        draw(s)

    y = Inches(5.24)
    xs, w = cols(3)
    for x, (label, body, accent) in zip(xs, [
        ("The human defines", human_does, TEXT_DIM),
        ("The LLM decides", llm_does, MINT),
        ("Who is in control", control, CYAN),
    ]):
        card(s, x, y, w, Inches(1.32), label, body, accent=accent,
             body_size=SZ_BODY_SM, pad=Inches(0.24))
    return s


def _diag_box(s, x, y, w, h, text, *, accent=CYAN, fill=PANEL, size=SZ_BODY_SM,
              bold=True):
    sh = rect(s, x, y, w, h, fill=fill, line=accent, line_pt=1.25)
    tf = sh.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.08)
    tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    write(tf, text, size=size, color=TEXT, bold=bold, align=PP_ALIGN.CENTER,
          space_after=0, line_spacing=1.1)
    return sh


def _label(s, x, y, w, text, *, color=TEXT_MUTE, size=Pt(10), align=PP_ALIGN.CENTER):
    _, tf = textbox(s, x, y, w, Inches(0.24))
    write(tf, text, size=size, color=color, align=align, space_after=0)


def s27_p1(deck):
    def draw(s):
        y = Inches(2.5)
        h = Inches(0.9)
        bw = Inches(2.0)
        x1 = M_L + Inches(1.0)
        x2 = x1 + Inches(3.4)
        x3 = x2 + Inches(3.4)
        _diag_box(s, x1, y, bw, h, "User", accent=STROKE_HI)
        _diag_box(s, x2, y, bw, h, "LLM", accent=MINT, fill=PANEL_HI)
        _diag_box(s, x3, y, bw, h, "Response", accent=STROKE_HI)
        arrow(s, x1 + bw, y + h // 2, x2, y + h // 2, color=CYAN)
        arrow(s, x2 + bw, y + h // 2, x3, y + h // 2, color=CYAN)
        _label(s, x1 + bw, y - Inches(0.3), Inches(1.4), "prompt")
        _label(s, x2 + bw, y - Inches(0.3), Inches(1.4), "completion")
        _label(s, M_L, y + Inches(1.3), CONTENT_W,
               "One turn in, one turn out. No tools, no loop, no state.",
               color=TEXT_DIM, size=SZ_BODY, align=PP_ALIGN.LEFT)

    s = _pattern(deck, 1, "Basic responder", "Entirely the human.",
                 "Every step of the flow, start to finish.",
                 "Nothing about control flow. It only produces text.", draw,
                 image="pattern_basic.png")
    notes(s, """
PATTERN 1 (2 min). This is where most teams already are and they call it AI. Say that
without judgement — it is genuinely useful, it is just not an agent.

Diagnostic question for the room: if you removed the LLM and put a human typist
there, would the program still work the same way? If yes, you are at pattern 1.
""")


def s28_p2(deck):
    def draw(s):
        y = Inches(2.35)
        bw = Inches(1.9)
        h = Inches(0.82)
        x1 = M_L + Inches(0.5)
        x2 = x1 + Inches(3.0)
        x3 = x2 + Inches(3.2)
        _diag_box(s, x1, y + Inches(0.7), bw, h, "User", accent=STROKE_HI)
        _diag_box(s, x2, y + Inches(0.7), bw, h, "LLM\nrouter", accent=MINT, fill=PANEL_HI)
        paths = ["Path A\nsummarise", "Path B\ntranslate", "Path C\nescalate"]
        for i, p in enumerate(paths):
            by = y + i * Inches(0.86)
            _diag_box(s, x3, by, Inches(2.3), Inches(0.72), p, accent=STROKE_HI,
                      size=Pt(11))
            arrow(s, x2 + bw, y + Inches(1.11), x3, by + Inches(0.36),
                  color=CYAN if i == 1 else STROKE_HI, pt=1.5 if i == 1 else 1)
        arrow(s, x1 + bw, y + Inches(1.11), x2, y + Inches(1.11), color=CYAN)
        _label(s, x3 + Inches(2.5), y + Inches(0.9), Inches(2.4),
               "The human wrote all three\npaths. The LLM only picks.",
               color=TEXT_DIM, size=SZ_BODY_SM, align=PP_ALIGN.LEFT)

    s = _pattern(deck, 2, "Router", "Mostly the human — the LLM only chooses a branch.",
                 "Every possible path, and the code inside each one.",
                 "Which single path this input should take.", draw,
                 image="pattern_router.png")
    notes(s, """
PATTERN 2 (2 min). Hugely underrated in production. It is deterministic where it
matters and flexible exactly where you want flexibility.

Recommend it directly: if you are building your first LLM feature and it must be
reliable, build a router, not an agent. You can always add autonomy later.
""")


def s29_p3(deck):
    def draw(s):
        y = Inches(2.45)
        h = Inches(0.86)
        x1 = M_L + Inches(0.4)
        x2 = x1 + Inches(3.1)
        x3 = x2 + Inches(3.5)
        _diag_box(s, x1, y + Inches(0.55), Inches(1.9), h, "User", accent=STROKE_HI)
        _diag_box(s, x2, y + Inches(0.55), Inches(2.1), h, "LLM", accent=MINT,
                  fill=PANEL_HI)
        tools = ["search_web()", "query_db()", "send_email()"]
        for i, t in enumerate(tools):
            by = y + i * Inches(0.8)
            _diag_box(s, x3, by, Inches(2.5), Inches(0.62), t, accent=VIOLET,
                      size=Pt(11), bold=False)
            arrow(s, x2 + Inches(2.1), y + Inches(0.98), x3, by + Inches(0.31),
                  color=VIOLET if i == 0 else STROKE_HI, pt=1.5 if i == 0 else 1)
        arrow(s, x1 + Inches(1.9), y + Inches(0.98), x2, y + Inches(0.98), color=CYAN)
        arrow(s, x3, y + Inches(0.31) + Inches(0.62), x2 + Inches(2.1),
              y + Inches(1.28), color=STROKE_HI, pt=1, dashed=True)
        _label(s, x3 + Inches(2.7), y + Inches(0.8), Inches(2.3),
               "The LLM picks the tool\nand writes the arguments.",
               color=TEXT_DIM, size=SZ_BODY_SM, align=PP_ALIGN.LEFT)

    s = _pattern(deck, 3, "Tool calling", "Shared — you own the tools, it owns the choices.",
                 "The set of tools available, and what each one is allowed to do.",
                 "Which tool to call, with what arguments, and when to stop calling.", draw,
                 image="pattern_toolcalling.png")
    notes(s, """
PATTERN 3 (2 min). This is the first genuinely agentic pattern and it is where Cursor
lives.

Two things go wrong here in practice: the model invents an argument the tool never
accepted, and the model loops on the same call. Both are handled by validating
arguments before execution and capping iterations. Mention both — they will hit them.
""")


def s30_p4(deck):
    def draw(s):
        top = Inches(2.28)
        _diag_box(s, M_L + Inches(4.5), top, Inches(2.9), Inches(0.78),
                  "Orchestrator", accent=MINT, fill=PANEL_HI)
        agents = [("Researcher", CYAN), ("Analyst", VIOLET), ("Writer", MINT),
                  ("Critic", AMBER)]
        aw = Inches(2.4)
        gap = Inches(0.42)
        total = 4 * aw + 3 * gap
        x0 = M_L + (CONTENT_W - total) // 2
        ay = top + Inches(1.5)
        for i, (nm, colr) in enumerate(agents):
            ax = x0 + i * (aw + gap)
            _diag_box(s, ax, ay, aw, Inches(0.78), nm, accent=colr)
            arrow(s, M_L + Inches(5.95), top + Inches(0.78), ax + aw // 2, ay,
                  color=STROKE_HI, pt=1)
            _diag_box(s, ax, ay + Inches(1.02), aw, Inches(0.56), "tools",
                      accent=STROKE, fill=BG_DEEP, size=Pt(10), bold=False)
            arrow(s, ax + aw // 2, ay + Inches(0.78), ax + aw // 2,
                  ay + Inches(1.02), color=STROKE_HI, pt=1)
        _label(s, M_L, ay + Inches(1.74), CONTENT_W,
               "Each agent has its own role, its own tools and its own model. "
               "Work is handed between them.",
               color=TEXT_DIM, size=SZ_BODY_SM, align=PP_ALIGN.CENTER)

    s = _pattern(deck, 4, "Multi-agent",
                 "Mostly the LLM — you set the structure, it sets the order.",
                 "The roles, the hierarchy, and which tools each agent may touch.",
                 "What happens next, who does it, and when the work is finished.", draw,
                 image="pattern_multiagent.png")
    notes(s, """
PATTERN 4 (2 min). This is the pattern we build after the break, so plant the hooks
now: named roles, tools per role, and work handed between them.

The counter-intuitive bit worth flagging: more agents is not better. Every handoff is
a place for context to get lost. Four focused agents beat nine vague ones, and you
will see exactly that in the demo.
""")
    return s


def s31_p5(deck):
    def draw(s):
        y = Inches(2.42)
        h = Inches(0.82)
        x1 = M_L + Inches(0.55)
        x2 = x1 + Inches(3.15)
        x3 = x2 + Inches(3.15)
        x4 = x3 + Inches(3.15)
        _diag_box(s, x1, y + Inches(0.5), Inches(2.4), h, "Goal", accent=STROKE_HI)
        _diag_box(s, x2, y + Inches(0.5), Inches(2.4), h, "LLM writes\nnew code",
                  accent=MINT, fill=PANEL_HI)
        _diag_box(s, x3, y + Inches(0.5), Inches(2.4), h, "Executes it",
                  accent=AMBER, fill=PANEL_HI)
        _diag_box(s, x4, y + Inches(0.5), Inches(2.4), h, "Reads result,\nrevises",
                  accent=CORAL, fill=PANEL_HI)
        for a, b in [(x1 + Inches(2.4), x2), (x2 + Inches(2.4), x3), (x3 + Inches(2.4), x4)]:
            arrow(s, a, y + Inches(0.91), b, y + Inches(0.91), color=CYAN)
        arrow(s, x4 + Inches(1.2), y + Inches(1.32), x2 + Inches(1.2),
              y + Inches(1.32), color=CORAL, pt=1.25, dashed=True)
        _label(s, x2, y + Inches(1.44), Inches(6.7), "loops until the goal is met",
               color=CORAL, size=Pt(10))
        _label(s, M_L, y + Inches(1.86), CONTENT_W,
               "No fixed tool set. The agent writes the tool it needs, runs it, and "
               "judges its own output.",
               color=TEXT_DIM, size=SZ_BODY_SM, align=PP_ALIGN.CENTER)

    s = _pattern(deck, 5, "Autonomous",
                 "The LLM, almost entirely. You set the goal and the boundary.",
                 "The goal, the sandbox, and the budget. Not the method.",
                 "Everything else — including writing and running code you never saw.", draw,
                 image="pattern_autonomous.png")
    notes(s, """
PATTERN 5 (2 min). Claude Code in plan-and-execute mode is the closest thing most of
the room will have touched.

Be precise about the risk: it is not that the model is malicious, it is that it will
run code you never read against whatever credentials the shell happens to have. The
control you have is the sandbox and the budget — which is exactly why the guardrails
slide at the end exists.
""")
    return s


def s32_ladder(deck):
    s = deck.slide()
    title(s, "The ladder, and where your tools sit", eyebrow_text="Recap")
    subtitle(s, "Pick the lowest rung that solves your problem. Autonomy you don't need is risk you didn't have to take.")

    xs, w = cols(5, gap=Inches(0.24))
    rungs = [
        ("01", "Basic\nresponder", "Human drives\neverything", "A prompt in your app", TEXT_DIM),
        ("02", "Router", "LLM picks\na branch", "Support triage, intent routing", CYAN),
        ("03", "Tool\ncalling", "LLM picks tools\nand arguments", "Cursor, ChatGPT with tools", VIOLET),
        ("04", "Multi-\nagent", "LLM controls\nthe flow", "CrewAI — what we build next", MINT),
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
RECAP (3 min). Tell them to photograph this one. It is the map for the rest of the
session and the thing they will use at work on Monday.

Two questions to leave them with: which rung is your current project on, and is it
there because you chose it or because the tutorial you followed was?

Transition: we are about to build on rung four.
""")
