"""Slides 33-46: CrewAI + the X case study, coding agents, wrap."""

from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

from theme import (
    AMBER, BG, BG_DEEP, CORAL, CYAN, CYAN_DEEP, MINT, PANEL, PANEL_HI, STROKE,
    STROKE_HI, TEXT, TEXT_DIM, TEXT_MUTE, VIOLET,
    BODY_Y, CONTENT_W, FONT, FONT_MONO, H, M_L, M_R, W,
    SZ_BODY, SZ_BODY_SM, SZ_EYEBROW, SZ_HERO, SZ_LABEL, SZ_SUB,
    arrow, card, code_block, eyebrow, rect, subtitle, textbox, title, write,
    notes, _fill, _line,
)
from slides_a import cols, divider, _diag_box, _label


# ------------------------------------------------- 05 CREWAI + X CASE STUDY

def s33_div5(deck):
    s = divider(deck, "05", "Section five · 35 minutes", "Building a crew, live",
                "CrewAI, four agents, and a real content-moderation problem.",
                accent=CYAN)

    x = W - M_R - Inches(4.6)
    rect(s, x, Inches(2.2), Inches(4.6), Inches(3.05), fill=PANEL, line=STROKE)
    _, tf = textbox(s, x + Inches(0.3), Inches(2.5), Inches(4.0), Inches(0.34))
    write(tf, "WHY ONE AGENT ISN'T ENOUGH", size=SZ_LABEL, color=CYAN, bold=True,
          space_after=0)
    _, tf = textbox(s, x + Inches(0.3), Inches(2.98), Inches(4.0), Inches(2.1))
    write(tf, [
        ("A single agent given four jobs does all four adequately and none of them "
         "well. Its prompt becomes a committee document.",
         {"size": SZ_BODY_SM, "color": TEXT_DIM, "space_after": Pt(12)}),
        ("Split the jobs and each agent gets a narrow prompt, its own tools, and its "
         "own model tier.",
         {"size": SZ_BODY_SM, "color": TEXT_DIM, "space_after": Pt(12)}),
        ("You also get something a single agent can never have: an agent whose only "
         "job is to disagree with the others.",
         {"size": SZ_BODY_SM, "color": MINT}),
    ])

    notes(s, """
TRANSITION (2 min). Break point — if you are running late, this is where you cut, not
later.

The last line is the argument for the whole section. A critic agent is the cheapest
quality intervention available and almost nobody builds one on their first crew.
""")


def s34_crewai_60s(deck):
    s = deck.slide()
    title(s, "CrewAI in sixty seconds", eyebrow_text="05 · The framework")
    subtitle(s, "A thin orchestration layer over pattern four. Roles, tasks, and a process that runs them.")

    xs, w = cols(2, gap=Inches(0.5))

    code_block(s, xs[0], BODY_Y + Inches(0.44), w, Inches(3.7), [
        "from crewai import Agent, Task, Crew, Process",
        "",
        "researcher = Agent(",
        '    role="Evidence Researcher",',
        '    goal="Find primary sources for a claim",',
        '    backstory="Ex-fact-checker. Trusts nothing.",',
        "    tools=[web_search],",
        '    llm="claude-sonnet-5",',
        ")",
        "",
        "task = Task(",
        '    description="Verify: {claim}",',
        '    expected_output="3 sources + a verdict",',
        "    agent=researcher,",
        ")",
        "",
        "crew = Crew(agents=[...], tasks=[...],",
        "            process=Process.sequential)",
        "result = crew.kickoff(inputs={...})",
    ], size=Pt(11.5))

    items = [
        ("It is mostly prompt scaffolding", "role, goal and backstory become a system "
         "prompt. Knowing that makes debugging obvious."),
        ("Tasks carry the contract", "expected_output is the most load-bearing field in "
         "the file. Vague here means garbage downstream."),
        ("The process is the control flow", "sequential or hierarchical — this is the "
         "one line that decides how autonomous your crew is."),
        ("Output is text, by default", "if you need structured data, say so explicitly "
         "or you will parse prose forever."),
    ]
    y = BODY_Y + Inches(0.44)
    for label, body in items:
        card(s, xs[1], y, w, Inches(0.88), label, body, accent=CYAN,
             body_size=SZ_BODY_SM, pad=Inches(0.2))
        y += Inches(0.96)

    notes(s, """
FRAMEWORK (4 min). Walk the code top to bottom once. Do not explain every parameter —
land three: role/goal/backstory is a prompt, expected_output is the contract, process
is the control flow.

The card that saves them the most time is the second one. Vague expected_output is
the number-one reason first crews produce mush.
""")


def s35_blocks(deck):
    s = deck.slide()
    title(s, "Five building blocks", eyebrow_text="05 · The framework")

    xs, w = cols(5, gap=Inches(0.24))
    blocks = [
        ("Agent", CYAN, "Who", ["A role, a goal, a backstory.",
                                "Its own tools and its own model.",
                                "Think 'job description', not 'function'."]),
        ("Task", VIOLET, "What", ["One unit of work with an expected output.",
                                  "Assigned to exactly one agent.",
                                  "Can consume earlier tasks' output."]),
        ("Tool", MINT, "How", ["A callable the agent may reach for.",
                               "Search, scrape, query, post.",
                               "The description sells it to the model."]),
        ("Crew", AMBER, "Together", ["The set of agents and the tasks they own.",
                                     "Holds shared context between steps.",
                                     "kickoff() starts the run."]),
        ("Process", CORAL, "In what order", ["Sequential: fixed pipeline, predictable.",
                                             "Hierarchical: a manager decides.",
                                             "Your autonomy dial."]),
    ]
    y = BODY_Y + Inches(0.22)
    for x, (name, accent, kicker, lines) in zip(xs, blocks):
        rect(s, x, y, w, Inches(3.85), fill=PANEL, line=STROKE)
        b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, Pt(3))
        _fill(b, accent)
        _line(b, None)
        b.shadow.inherit = False
        _, tf = textbox(s, x + Inches(0.22), y + Inches(0.28), w - Inches(0.44), Inches(0.26))
        write(tf, kicker.upper(), size=Pt(9), color=TEXT_MUTE, bold=True, space_after=0)
        _, tf = textbox(s, x + Inches(0.22), y + Inches(0.6), w - Inches(0.44), Inches(0.36))
        write(tf, name, size=Pt(19), color=accent, bold=True, space_after=0)
        _, tf = textbox(s, x + Inches(0.22), y + Inches(1.16), w - Inches(0.44), Inches(2.4))
        write(tf, lines, size=Pt(11.5), color=TEXT_DIM, space_after=Pt(9),
              line_spacing=1.2)

    _, tf = textbox(s, M_L, y + Inches(4.02), CONTENT_W, Inches(0.34))
    write(tf, "Everything else in CrewAI is convenience on top of these five.",
          size=SZ_BODY_SM, color=TEXT_MUTE, italic=True, space_after=0)

    notes(s, """
BUILDING BLOCKS (3 min). Reference slide — do not read all fifteen lines aloud.

Spend the time on Process, because that is the one that maps back to the ladder from
section 04. Sequential is rung four with training wheels; hierarchical is rung four
proper.
""")


def s36_process(deck):
    s = deck.slide()
    title(s, "Sequential or hierarchical", eyebrow_text="05 · The autonomy dial")
    subtitle(s, "The same agents. Very different amounts of control handed over.")

    xs, w = cols(2, gap=Inches(0.5))

    # sequential
    rect(s, xs[0], BODY_Y + Inches(0.42), w, Inches(3.6), fill=PANEL, line=STROKE)
    _, tf = textbox(s, xs[0] + Inches(0.3), BODY_Y + Inches(0.66), w - Inches(0.6), Inches(0.34))
    write(tf, "Sequential", size=Pt(18), color=CYAN, bold=True, space_after=0)
    bw = w - Inches(0.6)
    y = BODY_Y + Inches(1.2)
    for i, nm in enumerate(["Task 1 → Agent A", "Task 2 → Agent B", "Task 3 → Agent C"]):
        _diag_box(s, xs[0] + Inches(0.3), y, bw, Inches(0.6), nm, accent=CYAN,
                  size=Pt(12))
        if i < 2:
            arrow(s, xs[0] + Inches(0.3) + bw // 2, y + Inches(0.6),
                  xs[0] + Inches(0.3) + bw // 2, y + Inches(0.78), color=CYAN, pt=1.25)
        y += Inches(0.78)
    _, tf = textbox(s, xs[0] + Inches(0.3), BODY_Y + Inches(3.4), bw, Inches(0.5))
    write(tf, "You wrote the order. Predictable, debuggable, cheap. Start here.",
          size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)

    # hierarchical
    rect(s, xs[1], BODY_Y + Inches(0.42), w, Inches(3.6), fill=PANEL_HI, line=STROKE_HI)
    _, tf = textbox(s, xs[1] + Inches(0.3), BODY_Y + Inches(0.66), w - Inches(0.6), Inches(0.34))
    write(tf, "Hierarchical", size=Pt(18), color=MINT, bold=True, space_after=0)
    mx = xs[1] + Inches(0.3) + (bw - Inches(2.4)) // 2
    _diag_box(s, mx, BODY_Y + Inches(1.2), Inches(2.4), Inches(0.6), "Manager agent",
              accent=MINT, size=Pt(12), fill=BG_DEEP)
    sub_w = Inches(1.55)
    gap2 = (bw - 3 * sub_w) // 2
    sy = BODY_Y + Inches(2.28)
    for i, nm in enumerate(["Agent A", "Agent B", "Agent C"]):
        sx = xs[1] + Inches(0.3) + i * (sub_w + gap2)
        _diag_box(s, sx, sy, sub_w, Inches(0.6), nm, accent=STROKE_HI, size=Pt(12))
        arrow(s, mx + Inches(1.2), BODY_Y + Inches(1.8), sx + sub_w // 2, sy,
              color=MINT if i == 1 else STROKE_HI, pt=1.25 if i == 1 else 1)
    _, tf = textbox(s, xs[1] + Inches(0.3), BODY_Y + Inches(3.4), bw, Inches(0.5))
    write(tf, "The manager decides who works and when. More capable, much harder to "
              "reproduce.", size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)

    notes(s, """
PROCESS (3 min). Give the recommendation without hedging: build sequential first,
always. You cannot debug a hierarchical crew you do not already understand.

Also worth saying: hierarchical costs noticeably more, because the manager is doing
an LLM call every time it decides anything.
""")


def s37_case_problem(deck):
    s = deck.slide()
    title(s, "Case study: contradicting misinformation on X",
          eyebrow_text="05 · The problem", accent=CYAN)

    xs, w = cols(2, gap=Inches(0.5))

    rect(s, xs[0], BODY_Y + Inches(0.28), w, Inches(3.9), fill=PANEL, line=STROKE)
    _, tf = textbox(s, xs[0] + Inches(0.34), BODY_Y + Inches(0.54), w - Inches(0.68), Inches(0.34))
    write(tf, "The problem", size=Pt(18), color=CORAL, bold=True, space_after=0)
    y = BODY_Y + Inches(1.12)
    for t in ["Hundreds of millions of posts a day. No review process scales to that "
              "by hiring.",
              "Election and health claims spread fastest in the first few hours — "
              "exactly when verification is slowest.",
              "Coordinated campaigns look different from one person being wrong, and "
              "need different handling.",
              "A takedown is a blunt instrument. Context is usually the better answer."]:
        d = s.shapes.add_shape(MSO_SHAPE.OVAL, xs[0] + Inches(0.36), y + Inches(0.1),
                               Pt(5), Pt(5))
        _fill(d, CORAL)
        _line(d, None)
        d.shadow.inherit = False
        _, tf = textbox(s, xs[0] + Inches(0.72), y - Inches(0.02), w - Inches(1.08),
                        Inches(0.74))
        write(tf, t, size=SZ_BODY, color=TEXT_DIM, space_after=0)
        y += Inches(0.76)

    rect(s, xs[1], BODY_Y + Inches(0.28), w, Inches(3.9), fill=PANEL_HI, line=STROKE_HI)
    _, tf = textbox(s, xs[1] + Inches(0.34), BODY_Y + Inches(0.54), w - Inches(0.68), Inches(0.34))
    write(tf, "How X actually approaches it", size=Pt(18), color=MINT, bold=True,
          space_after=0)
    y = BODY_Y + Inches(1.12)
    for t in ["Community Notes is crowd-sourced. Contributors write and rate the "
              "context, not staff.",
              "A note only shows publicly once a bridging algorithm finds agreement "
              "across people who usually disagree.",
              "That design targets the hardest part of the problem: who gets to decide "
              "what is misleading.",
              "Published research points the right way — noted posts tend to be "
              "re-shared less, and authors delete them more often."]:
        d = s.shapes.add_shape(MSO_SHAPE.OVAL, xs[1] + Inches(0.36), y + Inches(0.1),
                               Pt(5), Pt(5))
        _fill(d, MINT)
        _line(d, None)
        d.shadow.inherit = False
        _, tf = textbox(s, xs[1] + Inches(0.72), y - Inches(0.02), w - Inches(1.08),
                        Inches(0.74))
        write(tf, t, size=SZ_BODY, color=TEXT_DIM, space_after=0)
        y += Inches(0.76)

    notes(s, """
CASE SETUP (3 min). Two deliberate choices here, and it is worth being open about
both.

First: no invented success metric. The old version of this deck claimed a 40%
reduction in misinformation spread. I could not source it, so it is gone. Directional
claims only — "re-shared less, deleted more often" is what the research supports.

Second: we are not rebuilding Community Notes. We are building the assistive layer in
front of it — surface the claim, gather evidence, draft the note. A human still
publishes. Say that explicitly or someone will assume we are automating censorship.
""")


def s38_crew_design(deck):
    s = deck.slide()
    title(s, "The crew we're about to build", eyebrow_text="05 · The design",
          accent=CYAN)

    xs, w = cols(4, gap=Inches(0.26))
    agents = [
        ("01", "Scout", CYAN, "Pulls candidate posts on a topic and filters out the "
                              "obvious noise.",
         "web_search\nx_search", "haiku 4.5"),
        ("02", "Claim extractor", VIOLET, "Turns a post into a single, checkable "
                                          "factual claim — or discards it.",
         "none", "haiku 4.5"),
        ("03", "Evidence researcher", MINT, "Finds primary sources for and against the "
                                            "claim. Cites everything.",
         "web_search\nscrape_page", "sonnet 5"),
        ("04", "Note writer + critic", AMBER, "Drafts the note, then attacks its own "
                                              "draft for bias and overreach.",
         "none", "opus 5"),
    ]
    y = BODY_Y + Inches(0.2)
    for i, (x, (num, name, accent, body, tools, model)) in enumerate(zip(xs, agents)):
        rect(s, x, y, w, Inches(3.5), fill=PANEL, line=STROKE)
        b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, Pt(3))
        _fill(b, accent)
        _line(b, None)
        b.shadow.inherit = False
        _, tf = textbox(s, x + Inches(0.24), y + Inches(0.28), w - Inches(0.48), Inches(0.3))
        write(tf, num, size=Pt(16), color=accent, bold=True, space_after=0)
        _, tf = textbox(s, x + Inches(0.24), y + Inches(0.66), w - Inches(0.48), Inches(0.6))
        write(tf, name, size=Pt(16), color=TEXT, bold=True, space_after=0,
              line_spacing=1.08)
        _, tf = textbox(s, x + Inches(0.24), y + Inches(1.42), w - Inches(0.48), Inches(1.1))
        write(tf, body, size=Pt(11.5), color=TEXT_DIM, space_after=0)
        _, tf = textbox(s, x + Inches(0.24), y + Inches(2.5), w - Inches(0.48), Inches(0.24))
        write(tf, "TOOLS", size=Pt(8.5), color=TEXT_MUTE, bold=True, space_after=Pt(3))
        _, tf = textbox(s, x + Inches(0.24), y + Inches(2.74), w - Inches(0.48), Inches(0.42))
        write(tf, tools.split("\n"), size=Pt(10.5), color=accent, font=FONT_MONO,
              space_after=Pt(1))
        _, tf = textbox(s, x + Inches(0.24), y + Inches(3.14), w - Inches(0.48), Inches(0.26))
        write(tf, model, size=Pt(10.5), color=TEXT_MUTE, font=FONT_MONO, space_after=0)
        if i < 3:
            cx = x + w
            arrow(s, cx, y + Inches(1.7), cx + Inches(0.24), y + Inches(1.7),
                  color=STROKE_HI, pt=1.25)

    band = rect(s, M_L, y + Inches(3.72), CONTENT_W, Inches(0.62), fill=BG_DEEP,
                line=CYAN_DEEP)
    _, tf = textbox(s, M_L + Inches(0.3), y + Inches(3.9), CONTENT_W - Inches(0.6),
                    Inches(0.36))
    write(tf, "Sequential process · mixed model tiers · a human publishes the note. "
              "Nothing here posts to X on its own.",
          size=SZ_BODY_SM, color=CYAN, bold=True, space_after=0)

    notes(s, """
DESIGN (4 min). Walk left to right, then make three points.

One: the model tiers are deliberately mixed. Extraction is cheap and mechanical, so it
runs on Haiku. The critic is where being wrong is expensive, so it runs on Opus. That
single decision is most of your cost control.

Two: agent four is both writer and critic on purpose. Ask the room whether that should
be two agents — it is a genuinely good argument and it is exactly the trade-off between
quality and token spend.

Three: point at the band. Nothing posts. Every demo of this kind should be able to say
that sentence.
""")


def s39_demo(deck):
    s = deck.slide(bg=BG_DEEP)

    for i in range(6):
        d = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(11.4) + (i % 3) * Inches(0.44),
                               Inches(0.9) + (i // 3) * Inches(0.44), Pt(6), Pt(6))
        _fill(d, CYAN if i % 2 == 0 else STROKE_HI)
        _line(d, None)
        d.shadow.inherit = False

    tri = s.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE, M_L, Inches(2.45),
                             Inches(0.62), Inches(0.7))
    tri.rotation = 90
    _fill(tri, CYAN)
    _line(tri, None)
    tri.shadow.inherit = False

    _, tf = textbox(s, M_L + Inches(1.0), Inches(2.4), Inches(9.5), Inches(0.9))
    write(tf, "Live demo", size=SZ_HERO, color=TEXT, bold=True, space_after=0)

    _, tf = textbox(s, M_L + Inches(1.0), Inches(3.4), Inches(9.0), Inches(0.5))
    write(tf, "Building the crew from an empty folder — including the parts that break.",
          size=SZ_SUB, color=TEXT_DIM, space_after=0)

    xs, w = cols(4, gap=Inches(0.26))
    steps = [
        ("Scaffold", "crewai create, project layout, where the config actually lives"),
        ("Wire the agents", "roles, goals, tools — and one deliberately vague prompt"),
        ("Run it", "watch the handoffs, watch the token counter"),
        ("Break it", "feed it something ambiguous and see what the critic does"),
    ]
    y = Inches(4.55)
    for x, (label, body) in zip(xs, steps):
        card(s, x, y, w, Inches(1.35), label, body, accent=CYAN,
             body_size=SZ_BODY_SM, pad=Inches(0.24))

    notes(s, """
DEMO (25 min). Run of show:

1. Scaffold (4 min) — `crewai create crew notes_crew`. Show agents.yaml and tasks.yaml.
   Make the point that the config IS the prompt.
2. Wire the agents (8 min) — build Scout and Claim Extractor properly. Leave the
   Evidence Researcher's expected_output deliberately vague: "research the claim".
3. First run (5 min) — it will produce something waffly. That is the lesson, not a
   mistake. Fix expected_output to "3 primary sources with URLs, plus supports /
   contradicts / unclear" and re-run. Night and day.
4. Break it on purpose (5 min) — feed it an opinion rather than a factual claim. A
   good crew declines. Show whether ours does.
5. Cost (3 min) — show the token count and translate it to money per run.

If the network dies: `results_cached.json` is committed in the repo. Talk through the
cached run rather than debugging live.

Do not fix typos silently. Let them see the loop.
""")


def s40_demo_debrief(deck):
    s = deck.slide()
    title(s, "What worked, what broke", eyebrow_text="05 · Debrief")

    xs, w = cols(3)
    blocks = [
        (MINT, "Held up well", [
            "Narrow roles. Each agent's prompt stayed short and specific.",
            "The critic caught overreach the writer was confident about.",
            "Mixed model tiers — most of the run cost pennies.",
            "Sequential order made every failure trivially locatable.",
        ]),
        (CORAL, "Broke, predictably", [
            "Vague expected_output produced confident mush.",
            "The researcher cited a source that did not say what it claimed.",
            "One tool call looped until the iteration cap stopped it.",
            "Context grew until the later agents lost the original claim.",
        ]),
        (CYAN, "What that teaches", [
            "Specify outputs like an API contract, not a wish.",
            "Never trust a citation an agent has not been made to quote.",
            "Cap iterations and cap spend before the first real run.",
            "Summarise between steps; do not pass raw tool output forward.",
        ]),
    ]
    for x, (accent, head, items) in zip(xs, blocks):
        rect(s, x, BODY_Y + Inches(0.18), w, Inches(4.0), fill=PANEL, line=STROKE)
        b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, BODY_Y + Inches(0.18), w, Pt(3))
        _fill(b, accent)
        _line(b, None)
        b.shadow.inherit = False
        _, tf = textbox(s, x + Inches(0.3), BODY_Y + Inches(0.52), w - Inches(0.6), Inches(0.34))
        write(tf, head, size=Pt(17), color=accent, bold=True, space_after=0)
        y = BODY_Y + Inches(1.08)
        for it in items:
            d = s.shapes.add_shape(MSO_SHAPE.OVAL, x + Inches(0.32), y + Inches(0.09),
                                   Pt(4.5), Pt(4.5))
            _fill(d, accent)
            _line(d, None)
            d.shadow.inherit = False
            _, tf = textbox(s, x + Inches(0.62), y - Inches(0.03), w - Inches(0.94),
                            Inches(0.76))
            write(tf, it, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
            y += Inches(0.76)

    notes(s, """
DEBRIEF (4 min). Adjust the middle column live to match what actually broke — if
something different went wrong, say so. The honesty is the value of this slide.

The third column is the takeaway sheet. "Specify outputs like an API contract" is the
single sentence most likely to improve their first crew.
""")


# ------------------------------------------------------ 06 CODING AGENTS

def s41_cursor(deck):
    s = deck.slide()
    title(s, "Cursor: an agent that asks permission",
          eyebrow_text="06 · Coding agents", accent=VIOLET)
    subtitle(s, "Pattern 3 on the ladder — tool calling, with you approving each step.")

    xs, w = cols(3)

    rect(s, xs[0], BODY_Y + Inches(0.42), w, Inches(3.6), fill=PANEL, line=STROKE)
    _, tf = textbox(s, xs[0] + Inches(0.3), BODY_Y + Inches(0.68), w - Inches(0.6), Inches(0.34))
    write(tf, "How it maps to the four pillars", size=Pt(15), color=VIOLET, bold=True,
          space_after=0)
    y = BODY_Y + Inches(1.22)
    for k, v in [("Planning", "Proposes an approach. You approve it."),
                 ("Tools", "Your codebase, docs, the web."),
                 ("Memory", "The conversation and the files you attach."),
                 ("Execution", "Writes the diff. You accept or reject.")]:
        _, tf = textbox(s, xs[0] + Inches(0.3), y, w - Inches(0.6), Inches(0.26))
        write(tf, k, size=SZ_BODY_SM, color=TEXT, bold=True, space_after=Pt(2))
        _, tf = textbox(s, xs[0] + Inches(0.3), y + Inches(0.26), w - Inches(0.6), Inches(0.34))
        write(tf, v, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
        y += Inches(0.68)
    _, tf = textbox(s, xs[0] + Inches(0.3), BODY_Y + Inches(3.5), w - Inches(0.6), Inches(0.4))
    write(tf, "You stay in control of every step — which is the feature, not a "
              "limitation.", size=SZ_BODY_SM, color=TEXT_MUTE, italic=True, space_after=0)

    rect(s, xs[1], BODY_Y + Inches(0.42), w, Inches(3.6), fill=PANEL_HI, line=STROKE_HI)
    _, tf = textbox(s, xs[1] + Inches(0.3), BODY_Y + Inches(0.68), w - Inches(0.6), Inches(0.34))
    write(tf, "Reach for it when", size=Pt(15), color=MINT, bold=True, space_after=0)
    y = BODY_Y + Inches(1.22)
    for t in ["You know which file is wrong.",
              "The change is small and you want to see every line.",
              "You are working inside an existing codebase with conventions.",
              "You are reviewing or refactoring rather than creating.",
              "You want the loop to be fast, not autonomous."]:
        _, tf = textbox(s, xs[1] + Inches(0.3), y, w - Inches(0.6), Inches(0.56))
        write(tf, "— " + t, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
        y += Inches(0.56)

    rect(s, xs[2], BODY_Y + Inches(0.42), w, Inches(3.6), fill=PANEL, line=STROKE)
    _, tf = textbox(s, xs[2] + Inches(0.3), BODY_Y + Inches(0.68), w - Inches(0.6), Inches(0.34))
    write(tf, "Where it stops", size=Pt(15), color=CORAL, bold=True, space_after=0)
    y = BODY_Y + Inches(1.22)
    for t in ["Workflows that span twenty files and an hour.",
              "Standing up a project from nothing.",
              "Anything crossing repository boundaries.",
              "Long-running processes it cannot watch.",
              "Architectural calls — it will happily make a bad one."]:
        _, tf = textbox(s, xs[2] + Inches(0.3), y, w - Inches(0.6), Inches(0.56))
        write(tf, "— " + t, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
        y += Inches(0.56)

    notes(s, """
CURSOR 1 (3 min). Frame it as a deliberate design point, not a weaker tool. Approving
each step is what you want when you know the code.

The last bullet in the right column is the one people get burned by: it will make an
architectural decision with total confidence, and it has no idea what your system
looks like in six months.
""")


def s42_cursor_tips(deck):
    s = deck.slide()
    title(s, "Getting more out of Cursor", eyebrow_text="06 · Coding agents",
          accent=VIOLET)

    xs, w = cols(2, gap=Inches(0.5))
    tips = [
        ("Keep context clean", "Below about half the window. A cluttered context "
                               "degrades output faster than a weaker model does."),
        ("Write the rules file", "Project conventions in .cursorrules. Written once, "
                                 "obeyed every time — the highest-return five minutes "
                                 "you will spend."),
        ("Show, don't describe", "Point at an existing function that does it right. "
                                 "One example beats three paragraphs of prose."),
        ("New chat per task", "Context bleeds. A fresh chat is free; a confused agent "
                              "is not."),
        ("Read every diff", "Accepting without reading is how subtle bugs get merged "
                            "with your name on the commit."),
        ("Know when to switch", "The moment you are approving your tenth change in a "
                                "row, you are in the wrong tool."),
    ]
    y0 = BODY_Y + Inches(0.16)
    for i, (label, body) in enumerate(tips):
        x = xs[i % 2]
        y = y0 + (i // 2) * Inches(1.36)
        rect(s, x, y, w, Inches(1.2), fill=PANEL, line=STROKE)
        n = s.shapes.add_shape(MSO_SHAPE.OVAL, x + Inches(0.26), y + Inches(0.32),
                               Inches(0.42), Inches(0.42))
        _fill(n, BG_DEEP)
        _line(n, VIOLET)
        n.shadow.inherit = False
        tf = n.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        write(tf, f"{i + 1}", size=Pt(12), color=VIOLET, bold=True,
              align=PP_ALIGN.CENTER, space_after=0)
        _, tf = textbox(s, x + Inches(0.86), y + Inches(0.24), w - Inches(1.16), Inches(0.3))
        write(tf, label, size=SZ_BODY, color=TEXT, bold=True, space_after=0)
        _, tf = textbox(s, x + Inches(0.86), y + Inches(0.58), w - Inches(1.16), Inches(0.5))
        write(tf, body, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)

    notes(s, """
CURSOR 2 (3 min). Tips two and six are the ones worth the airtime.

Six is the transition into Claude Code: the tenth approval in a row is the signal that
the task outgrew the tool. Say it, then move.
""")


def s43_claude_code(deck):
    s = deck.slide()
    title(s, "Claude Code: an agent that gets on with it",
          eyebrow_text="06 · Coding agents", accent=VIOLET)
    subtitle(s, "Rungs four and five — it plans, executes and only comes back when it needs you.")

    label_w = Inches(3.3)
    col_w = int((CONTENT_W - label_w - Inches(0.24)) / 2)
    x_c = M_L + label_w + Inches(0.12)
    x_cc = x_c + col_w + Inches(0.12)

    hy = BODY_Y + Inches(0.5)
    for x, txt, colr in [(x_c, "Cursor", TEXT_DIM), (x_cc, "Claude Code", MINT)]:
        _, tf = textbox(s, x + Inches(0.26), hy, col_w - Inches(0.5), Inches(0.3))
        write(tf, txt.upper(), size=SZ_LABEL, color=colr, bold=True, space_after=0)

    rows = [
        ("“Refactor the auth system”", "You plan each file and approve each change",
         "It writes the plan, then executes the whole refactor"),
        ("“Build a user management API”", "You steer it endpoint by endpoint",
         "It builds the routes, models and tests together"),
        ("“Add tests to this project”", "You say what to test",
         "It reads the code, decides what matters, writes the suite"),
        ("“Why is staging failing?”", "You paste in logs and ask",
         "It reads the logs, reproduces, and proposes the fix"),
    ]
    y = hy + Inches(0.36)
    h = Inches(0.76)
    for label, a, b in rows:
        _, tf = textbox(s, M_L, y + Inches(0.2), label_w, Inches(0.42))
        write(tf, label, size=SZ_BODY_SM, color=TEXT, bold=True, italic=True, space_after=0)
        rect(s, x_c, y, col_w, h, fill=PANEL, line=STROKE)
        _, tf = textbox(s, x_c + Inches(0.24), y + Inches(0.2), col_w - Inches(0.48), Inches(0.44))
        write(tf, a, size=SZ_BODY_SM, color=TEXT_MUTE, space_after=0)
        rect(s, x_cc, y, col_w, h, fill=PANEL_HI, line=STROKE_HI)
        _, tf = textbox(s, x_cc + Inches(0.24), y + Inches(0.2), col_w - Inches(0.48), Inches(0.44))
        write(tf, b, size=SZ_BODY_SM, color=TEXT, space_after=0)
        y += h + Inches(0.1)

    _, tf = textbox(s, M_L, y + Inches(0.04), CONTENT_W, Inches(0.34))
    write(tf, "Same underlying capability. The difference is how much of the loop you "
              "are standing inside.", size=SZ_BODY, color=CYAN, bold=True, space_after=0)

    notes(s, """
CLAUDE CODE 1 (3 min). The table does the work — pick row one and row four and skip
the rest.

Be fair to both tools. This is not a ranking. The right question is how much of the
loop you want to stand inside for this particular task, and the answer changes hour
to hour.
""")


def s44_claude_code_tips(deck):
    s = deck.slide()
    title(s, "Driving Claude Code well", eyebrow_text="06 · Coding agents",
          accent=VIOLET)

    xs, w = cols(3)

    rect(s, xs[0], BODY_Y + Inches(0.2), w, Inches(3.9), fill=PANEL, line=STROKE)
    _, tf = textbox(s, xs[0] + Inches(0.3), BODY_Y + Inches(0.46), w - Inches(0.6), Inches(0.34))
    write(tf, "CLAUDE.md is the lever", size=Pt(15), color=CYAN, bold=True, space_after=0)
    y = BODY_Y + Inches(1.0)
    for k, v in [("Project", "Stack, architecture, what this thing is for."),
                 ("Standards", "Conventions, test requirements, what never to touch."),
                 ("Decisions", "Constraints and the reasoning behind them."),
                 ("Boundaries", "What it may change without asking. Be explicit.")]:
        _, tf = textbox(s, xs[0] + Inches(0.3), y, w - Inches(0.6), Inches(0.26))
        write(tf, k, size=SZ_BODY_SM, color=TEXT, bold=True, space_after=Pt(2))
        _, tf = textbox(s, xs[0] + Inches(0.3), y + Inches(0.26), w - Inches(0.6), Inches(0.4))
        write(tf, v, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
        y += Inches(0.72)
    _, tf = textbox(s, xs[0] + Inches(0.3), BODY_Y + Inches(3.5), w - Inches(0.6), Inches(0.4))
    write(tf, "Every autonomous decision it makes traces back to this file.",
          size=SZ_BODY_SM, color=TEXT_MUTE, italic=True, space_after=0)

    rect(s, xs[1], BODY_Y + Inches(0.2), w, Inches(3.9), fill=PANEL_HI, line=STROKE_HI)
    _, tf = textbox(s, xs[1] + Inches(0.3), BODY_Y + Inches(0.46), w - Inches(0.6), Inches(0.34))
    write(tf, "Working habits", size=Pt(15), color=MINT, bold=True, space_after=0)
    y = BODY_Y + Inches(1.0)
    for i, t in enumerate([
        "State the goal and the success test. Not the steps.",
        "Use plan mode for anything you cannot describe in one sentence.",
        "Let it run. Interrupting mid-plan is how you get half a refactor.",
        "Review the output, not the process.",
        "Set checkpoints where a wrong call would be expensive.",
    ], 1):
        _, tf = textbox(s, xs[1] + Inches(0.3), y, Inches(0.3), Inches(0.3))
        write(tf, f"{i:02d}", size=Pt(11), color=MINT, bold=True, font=FONT_MONO,
              space_after=0)
        _, tf = textbox(s, xs[1] + Inches(0.72), y - Inches(0.02), w - Inches(1.06),
                        Inches(0.62))
        write(tf, t, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
        y += Inches(0.62)

    rect(s, xs[2], BODY_Y + Inches(0.2), w, Inches(3.9), fill=PANEL, line=STROKE)
    _, tf = textbox(s, xs[2] + Inches(0.3), BODY_Y + Inches(0.46), w - Inches(0.6), Inches(0.34))
    write(tf, "Where it struggles", size=Pt(15), color=CORAL, bold=True, space_after=0)
    y = BODY_Y + Inches(1.0)
    for t in ["Very large codebases — context is finite and it will run out.",
              "Domains where the knowledge lives in someone's head, not the repo.",
              "Real-time collaboration with a room full of people.",
              "Taste calls. UI and UX decisions still need a human with an opinion.",
              "Anything where being 90% right is worse than not trying."]:
        _, tf = textbox(s, xs[2] + Inches(0.3), y, w - Inches(0.6), Inches(0.62))
        write(tf, "— " + t, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
        y += Inches(0.62)

    notes(s, """
CLAUDE CODE 2 (3 min). Two habits carry the slide: goal-not-steps, and let it run.

"Let it run" is the hardest for experienced engineers — the instinct to grab the wheel
at the first suspicious step is strong, and it produces half-finished work more often
than it prevents mistakes.

Last bullet on the right is the honest close: 90% right is sometimes worse than not
trying, and knowing which tasks those are is judgement no tool supplies.
""")


# ------------------------------------------------------------- 07 WRAP

def s45_strategy(deck):
    s = deck.slide()
    title(s, "Choosing well, and not getting burned", eyebrow_text="07 · Wrap")

    xs, w = cols(2, gap=Inches(0.5))

    rect(s, xs[0], BODY_Y + Inches(0.16), w, Inches(4.0), fill=PANEL, line=STROKE)
    _, tf = textbox(s, xs[0] + Inches(0.32), BODY_Y + Inches(0.44), w - Inches(0.64), Inches(0.34))
    write(tf, "Right tool, right phase", size=Pt(17), color=CYAN, bold=True, space_after=0)
    y = BODY_Y + Inches(1.0)
    for k, v, colr in [
        ("Understand the problem", "Claude.ai — think out loud, no side effects", TEXT_DIM),
        ("Small, known change", "Cursor — you see every line", VIOLET),
        ("Build it end to end", "Claude Code — goal in, working feature out", MINT),
        ("Repeatable multi-step work", "A crew — CrewAI, roles and handoffs", CYAN),
        ("Ship it", "A human. Always a human.", AMBER),
    ]:
        _, tf = textbox(s, xs[0] + Inches(0.32), y, Inches(2.7), Inches(0.34))
        write(tf, k, size=SZ_BODY_SM, color=TEXT, bold=True, space_after=0)
        _, tf = textbox(s, xs[0] + Inches(3.1), y, w - Inches(3.44), Inches(0.34))
        write(tf, v, size=SZ_BODY_SM, color=colr, space_after=0)
        y += Inches(0.62)

    rect(s, xs[1], BODY_Y + Inches(0.16), w, Inches(4.0), fill=PANEL, line=CORAL,
         line_pt=1.25)
    _, tf = textbox(s, xs[1] + Inches(0.32), BODY_Y + Inches(0.44), w - Inches(0.64), Inches(0.34))
    write(tf, "Guardrails, non-negotiable", size=Pt(17), color=CORAL, bold=True,
          space_after=0)
    y = BODY_Y + Inches(1.0)
    for t in ["No agent gets production credentials. Staging, scoped keys, nothing else.",
              "Read generated code before it merges. All of it.",
              "Cap iterations and cap spend before the first real run.",
              "Validate every external call — the agent will trust what comes back.",
              "Keep secrets and customer data out of prompts and out of logs.",
              "Log what the agent did, not just what it said."]:
        d = s.shapes.add_shape(MSO_SHAPE.OVAL, xs[1] + Inches(0.34), y + Inches(0.09),
                               Pt(4.5), Pt(4.5))
        _fill(d, CORAL)
        _line(d, None)
        d.shadow.inherit = False
        _, tf = textbox(s, xs[1] + Inches(0.64), y - Inches(0.03), w - Inches(0.98),
                        Inches(0.58))
        write(tf, t, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
        y += Inches(0.58)

    notes(s, """
WRAP 1 (3 min). Left side is the decision table they will actually use. Right side is
the one that keeps them employed.

If you only have time for one bullet on the right, take the first. Every agent
incident story starts with credentials that were broader than they needed to be.
""")


def s46_close(deck):
    s = deck.slide(bg=BG_DEEP)
    title(s, "Do these three things this week", eyebrow_text="07 · Where to start")

    xs, w = cols(3)
    steps = [
        ("01", CYAN, "Build one router", "Not an agent. A router. Take a real task at "
         "work with three or four known outcomes and let a model pick the branch. "
         "You will learn more from this than from any tutorial."),
        ("02", VIOLET, "Write one CLAUDE.md", "For the repo you touch most. Stack, "
         "conventions, what never to change. Then give Claude Code a real task and "
         "watch how differently it behaves."),
        ("03", MINT, "Clone today's crew and break it", "Change one expected_output to "
         "something vague and re-run it. Seeing the quality collapse is what makes the "
         "lesson stick."),
    ]
    y = BODY_Y + Inches(0.3)
    for x, (num, accent, head, body) in zip(xs, steps):
        rect(s, x, y, w, Inches(3.05), fill=PANEL, line=STROKE)
        b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, Pt(3))
        _fill(b, accent)
        _line(b, None)
        b.shadow.inherit = False
        _, tf = textbox(s, x + Inches(0.32), y + Inches(0.34), w - Inches(0.64), Inches(0.4))
        write(tf, num, size=Pt(24), color=accent, bold=True, space_after=0)
        _, tf = textbox(s, x + Inches(0.32), y + Inches(0.92), w - Inches(0.64), Inches(0.4))
        write(tf, head, size=Pt(17), color=TEXT, bold=True, space_after=0)
        _, tf = textbox(s, x + Inches(0.32), y + Inches(1.5), w - Inches(0.64), Inches(1.3))
        write(tf, body, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)

    band = rect(s, M_L, y + Inches(3.34), CONTENT_W, Inches(0.8), fill=PANEL_HI,
                line=CYAN_DEEP)
    _, tf = textbox(s, M_L + Inches(0.34), y + Inches(3.5), Inches(8.0), Inches(0.5))
    write(tf, "The people who get good at this are the ones who run agents daily and "
              "learn exactly where they lie.",
          size=SZ_BODY, color=TEXT, bold=True, space_after=0)
    _, tf = textbox(s, W - M_R - Inches(3.4), y + Inches(3.54), Inches(3.06), Inches(0.4))
    write(tf, "Thinklytics AI", size=SZ_SUB, color=CYAN, bold=True,
          align=PP_ALIGN.RIGHT, space_after=0)

    notes(s, """
CLOSE (2 min). Three concrete actions, deliberately small enough to actually happen.

Number one is the one to push hardest. Everyone wants to build the crew; almost
nobody has built a solid router, and the router teaches the fundamentals with a
fraction of the failure surface.

Then open the floor. Expected questions: cost at scale, which framework, and whether
this replaces junior engineers. You have honest answers to all three from earlier in
the deck — point back at slide 25 for the last one.
""")
