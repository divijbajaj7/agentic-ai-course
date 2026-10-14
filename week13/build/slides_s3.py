"""Week 13 · Session 3 — teams of agents."""

from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

from theme import (AMBER, BG_DEEP, CORAL, CYAN, MINT, PANEL, PANEL_HI, STROKE, STROKE_HI, TEXT,
                   TEXT_DIM, TEXT_MUTE, VIOLET, BODY_Y, CONTENT_W, M_L, M_R, W,
                   SZ_BODY, SZ_BODY_SM, SZ_EYEBROW,
                   arrow, badge, card, code_block, cols, diag_box, elbow_arrow, label, rect, table,
                   textbox, title, write, notes)
from common import band, bullets, divider, qna, title_slide
from slides_s1 import agenda


def s35_title(deck):
    s = title_slide(deck, "Week 13  ·  Session 3", "Teams of agents",
                    "Fan out, nest, supervise",
                    ["Send, subgraphs and a supervisor.",
                     "Project: a blog team — parallel writers, a fact-checker each, a human signs it off."], VIOLET)
    notes(s, """
OPEN (2 min). One agent with twenty tools gets confused, the same way one person doing every
job does. Today: three ways to split work, and the decision of when to let a model do the
splitting.
""")


def s36_agenda(deck):
    agenda(deck, "Two and a half hours", [
        ("0:00", "Why teams", "10 min", "Three building blocks, one decision", VIOLET),
        ("0:10", "Send: fan out, gather", "25 min", "N parallel copies, decided at run time", CYAN),
        ("0:35", "Subgraphs", "20 min", "A tested unit: research → write → fact-check", MINT),
        ("0:55", "A supervisor", "25 min", "A model that routes between specialists", VIOLET),
        ("1:20", "Break", "15 min", "", TEXT_MUTE),
        ("1:35", "Project: the blog team", "45 min", "Outline ⏸ · parallel sections · sign-off ⏸", CORAL),
        ("2:20", "Wrap: weeks 10–13", "10 min", "The same loop, four ways", AMBER),
    ], VIOLET)


def s37_blocks(deck):
    s = deck.slide()
    title(s, "Three ways to split the work", eyebrow_text="Why teams", accent=VIOLET)
    xs, w = cols(3, gap=Inches(0.3))
    for x, (head, what, when, acc) in zip(xs, [
        ("Send", "one step fans out into N parallel copies; a reducer gathers them",
         "the same job, many times: grade 50 reviews, write 4 sections", CYAN),
        ("Subgraph", "a whole compiled graph used as one node",
         "a reusable, testable unit: research → write → fact-check", MINT),
        ("Supervisor", "a model picks which specialist works next; control always returns to it",
         "open-ended jobs where the order isn't known in advance", VIOLET),
    ]):
        rect(s, x, BODY_Y + Inches(0.15), w, Inches(2.85), fill=PANEL, line=acc)
        _, tf = textbox(s, x + Inches(0.3), BODY_Y + Inches(0.38), w - Inches(0.6), Inches(0.5))
        write(tf, head, size=Pt(22), color=acc, bold=True, space_after=0)
        _, tf = textbox(s, x + Inches(0.3), BODY_Y + Inches(1.0), w - Inches(0.6), Inches(0.9))
        write(tf, what, size=SZ_BODY_SM, color=TEXT, space_after=0)
        _, tf = textbox(s, x + Inches(0.3), BODY_Y + Inches(1.95), w - Inches(0.6), Inches(0.9))
        write(tf, when, size=Pt(12), color=TEXT_MUTE, italic=True, space_after=0)
    band(s, BODY_Y + Inches(3.35), "The decision: know the steps? Draw a workflow. Don't? Let a supervisor pick.",
         accent=VIOLET, h=Inches(0.6))
    notes(s, "BLOCKS (8 min). The band is Session 1's rule, extended to teams.")


def s38_div_blocks(deck):
    s = divider(deck, "01", "Building blocks · 70 minutes", "Send, subgraphs, a supervisor",
                "Notebook Parts 1–3.", accent=CYAN)
    notes(s, "TRANSITION. Open 03_multi_agent_teams.ipynb.")


def s39_send(deck):
    s = deck.slide()
    title(s, "Send: one copy per item, all at once", eyebrow_text="Part 1 · fan out, gather back", accent=CYAN)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.05), w, Inches(2.75), [
        "class Batch(TypedDict):",
        "    reviews: list[str]",
        "    grades: Annotated[list, operator.add]",
        "",
        "def fan_out(state):",
        "    return [Send(\"grade_one\", {\"i\": i, \"text\": t})",
        "            for i, t in enumerate(state[\"reviews\"])]",
        "",
        "b.add_conditional_edges(START, fan_out, [\"grade_one\"])",
    ], size=Pt(10.5))
    y0 = BODY_Y + Inches(0.15)
    diag_box(s, xs[1], y0 + Inches(1.0), Inches(1.2), Inches(0.55), "fan_out", accent=CYAN, size=Pt(11))
    for k in range(4):
        yy = y0 + k * Inches(0.66)
        diag_box(s, xs[1] + Inches(2.0), yy, Inches(1.6), Inches(0.5), "grade_one" if k < 3 else "… × 6",
                 accent=VIOLET, fill=PANEL_HI, size=Pt(11))
        arrow(s, xs[1] + Inches(1.2), y0 + Inches(1.27), xs[1] + Inches(2.0), yy + Inches(0.25), color=STROKE_HI)
        arrow(s, xs[1] + Inches(3.6), yy + Inches(0.25), xs[1] + Inches(4.4), y0 + Inches(1.27), color=STROKE_HI)
    diag_box(s, xs[1] + Inches(4.4), y0 + Inches(1.0), Inches(1.4), Inches(0.55), "grades +=", accent=MINT, size=Pt(11))
    bullets(s, M_L, BODY_Y + Inches(3.0), CONTENT_W, [
        "Each copy gets its payload, not the whole state.",
        "They finish in any order — carry an index, sort afterwards.",
        "Without a reducer on grades, six copies writing one key in one step is an error.",
    ], accent=CYAN, size=SZ_BODY_SM, step=Inches(0.36))
    band(s, BODY_Y + Inches(4.15), "Live: 6 reviews graded in 1.1 s with Send, 4.0 s one after another.",
         accent=CYAN, h=Inches(0.55))
    notes(s, """
SEND (15 min). The number of copies is decided at run time by the data — unlike Session 1,
where every branch was drawn in advance. Sync invoke runs the copies on a thread pool.
Watch rate limits when N gets large (exercise 1).
""")


def s40_subgraph(deck):
    s = deck.slide()
    title(s, "A subgraph is a tested unit you reuse", eyebrow_text="Part 2 · subgraphs", accent=MINT)
    y0 = BODY_Y + Inches(0.3)
    bw = Inches(1.9)
    X = [M_L + Inches(0.2) + i * Inches(2.7) for i in range(3)]
    for x, t, acc, llm in zip(X, ["research\n(KB search)", "write", "fact_check"], [CYAN, VIOLET, CORAL],
                              [False, True, True]):
        diag_box(s, x, y0, bw, Inches(0.7), t, accent=acc, fill=PANEL_HI if llm else PANEL, size=Pt(12))
    for i in range(2):
        arrow(s, X[i] + bw, y0 + Inches(0.35), X[i + 1], y0 + Inches(0.35), color=STROKE_HI)
    elbow_arrow(s, [(X[2] + bw // 2, y0 + Inches(0.7)), (X[2] + bw // 2, y0 + Inches(1.15)),
                    (X[1] + bw // 2, y0 + Inches(1.15)), (X[1] + bw // 2, y0 + Inches(0.7))], color=CORAL)
    label(s, X[1] + Inches(0.5), y0 + Inches(1.2), Inches(3.4), "unsupported claims: rewrite (max 2 drafts)",
          color=CORAL, size=Pt(10))
    arrow(s, X[2] + bw, y0 + Inches(0.35), X[2] + bw + Inches(0.8), y0 + Inches(0.35), color=MINT)
    label(s, X[2] + bw + Inches(0.85), y0 + Inches(0.23), Inches(1.2), "section", color=MINT, size=Pt(11),
          align=PP_ALIGN.LEFT, bold=True)
    y = table(s, M_L, y0 + Inches(1.75), CONTENT_W,
              ["To embed it", "How", "When"],
              [["same keys", "parent.add_node(\"section\", section_writer)", "the schemas share keys"],
               ["different keys", "call section_writer.invoke(...) inside a node, translate in and out",
                "the project: blog state ≠ section state"]],
              col_ratios=[0.7, 1.9, 1.1], row_h=Inches(0.52), accent=MINT, size=Pt(12))
    band(s, y + Inches(0.2), "Build it, test it alone, then drop it into bigger graphs.", accent=MINT, h=Inches(0.55))
    notes(s, """
SUBGRAPH (12 min). Run the standalone test cell: "What is smart charging?" passed on the
first draft with nothing flagged. The writer is told to use only its sources.
""")


def s41_checker(deck):
    s = deck.slide()
    title(s, "Why keep a checker if the writer behaves?", eyebrow_text="Part 2 · a prompt is not a guarantee",
          accent=CORAL)
    badge(s, W - M_R - Inches(1.6), Inches(0.66), "photograph this", color=CORAL)
    xs, w = cols(2, gap=Inches(0.5))
    label(s, xs[0], BODY_Y + Inches(0.02), w, "\"MAKE IT EXCITING AND SPECIFIC\" — NO SOURCES", color=TEXT_MUTE,
          size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    rect(s, xs[0], BODY_Y + Inches(0.35), w, Inches(2.75), fill=BG_DEEP, line=STROKE_HI)
    _, tf = textbox(s, xs[0] + Inches(0.25), BODY_Y + Inches(0.55), w - Inches(0.5), Inches(2.4))
    write(tf, "“Our latest battery upgrade boosts your device's life by an incredible 40%… the new "
              "fast-charging tech gets you from 0 to 80% in just 30 minutes… enhanced durability and "
              "smarter energy management…”", size=Pt(14), color=TEXT, italic=True, space_after=0)
    label(s, xs[1], BODY_Y + Inches(0.02), w, "THE SAME FACT-CHECKER", color=CORAL, size=SZ_EYEBROW,
          align=PP_ALIGN.LEFT, bold=True)
    bullets(s, xs[1], BODY_Y + Inches(0.45), w, [
        "✗  40% longer battery life — not in the sources",
        "✗  0 to 80% in 30 minutes — not in the sources",
        "✗  enhanced durability, smarter energy management",
        "✗  \"much better\", \"more reliable\"",
    ], accent=CORAL, size=SZ_BODY_SM, step=Inches(0.55))
    band(s, BODY_Y + Inches(3.4), "Nothing in the KB mentions a battery upgrade. One extra call per section stops "
                                  "an invented number reaching customers.", accent=CORAL, h=Inches(0.8))
    notes(s, """
CHECKER (8 min). Real output. In rehearsal, one run of the same prompt described the Orbit
as if it were a scooter ("30% more ride time… an extra 15 miles"). With no sources, "specific"
means "invented". The constrained writer passed every time we tried it; the checker is
insurance for the day it doesn't.
""")


def s42_supervisor(deck):
    s = deck.slide()
    title(s, "A supervisor routes; specialists work", eyebrow_text="Part 3 · the hub", accent=VIOLET)
    cx, cy = M_L + Inches(2.4), BODY_Y + Inches(1.35)
    diag_box(s, cx, cy, Inches(1.9), Inches(0.7), "supervisor", accent=VIOLET, fill=PANEL_HI, size=Pt(13))
    for (dx, dy, t, acc, tools) in [(-2.2, -1.3, "researcher", CYAN, "search_kb"),
                                    (2.2, -1.3, "analyst", AMBER, "ticket_stats"),
                                    (0, 1.45, "writer", MINT, "no tools")]:
        x, y = cx + Inches(dx), cy + Inches(dy)
        diag_box(s, x, y, Inches(1.9), Inches(0.6), f"{t}\n{tools}", accent=acc, size=Pt(11))
        arrow(s, cx + Inches(0.95), cy + (0 if dy < 0 else Inches(0.7)), x + Inches(0.95),
              y + (Inches(0.6) if dy < 0 else 0), color=acc)
    label(s, M_L, BODY_Y + Inches(3.45), Inches(6.3), "every worker returns to the supervisor · MAX_HANDOFFS = 6",
          color=TEXT_MUTE, size=Pt(11))
    xr = M_L + Inches(6.6)
    label(s, xr, BODY_Y + Inches(0.02), CONTENT_W - Inches(6.6), "LIVE — \"FIVE-LINE CEO UPDATE ON THE ORBIT\"",
          color=TEXT_MUTE, size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    code_block(s, xr, BODY_Y + Inches(0.35), CONTENT_W - Inches(6.6), Inches(2.1), [
        "supervisor → researcher: what went wrong,",
        "                         is it fixed?",
        "supervisor → analyst: ticket count, peak",
        "supervisor → writer: five-line update",
        "supervisor → FINISH",
    ], size=Pt(11))
    code_block(s, xr, BODY_Y + Inches(2.6), CONTENT_W - Inches(6.6), Inches(1.05), [
        "\"…215 support tickets, peaking at 71 in",
        " the week of 2026-W12…\"   ✓ matches the data",
    ], size=Pt(10.5))
    notes(s, """
SUPERVISOR (15 min). Nobody drew the order researcher → analyst → writer; the supervisor chose
it from the request. Each worker is a create_agent from last week with only the tools for its
job. Try the one-worker question from the notebook ("which week had the most orbit-heat
tickets?") and watch the path shrink.
""")


def s43_compare(deck):
    s = deck.slide()
    title(s, "Workflow, supervisor or handoffs?", eyebrow_text="Part 3 · choosing", accent=VIOLET)
    y = table(s, M_L, BODY_Y + Inches(0.05), CONTENT_W,
              ["", "Workflow (you draw it)", "Supervisor (hub)", "Handoffs (relay, Week 11)"],
              [["Who picks the next step", "your edges", "a routing model", "the agent that's working"],
               ["Cost per step", "none", "one extra model call", "none"],
               ["Where the budget lives", "your routers", "one place: the hub", "every agent"],
               ["Testable path", "yes — assert on it", "per run, from the trace", "per run"],
               ["Use when", "steps are known", "order depends on the request", "a conversation moves between desks"]],
              col_ratios=[1.0, 1.1, 1.1, 1.2], row_h=Inches(0.52), accent=VIOLET, size=Pt(12))
    band(s, y + Inches(0.2), "Most production systems: a workflow on the outside, a model choosing only inside "
                             "one node.", accent=VIOLET, h=Inches(0.6))
    notes(s, "COMPARE (7 min). Map Week 11's travel concierge desks onto the right-hand column.")


def s44_div_project(deck):
    s = divider(deck, "02", "Project · 45 minutes", "The Nimbus blog team",
                "Known steps, so it's a workflow — with Send and a subgraph inside.", accent=CORAL)
    notes(s, "TRANSITION. Notebook Part 4.")


def s45_blog_graph(deck):
    s = deck.slide()
    title(s, "Plan, approve, write in parallel, edit, sign off", eyebrow_text="Part 4 · the graph", accent=CORAL)
    y0 = BODY_Y + Inches(0.55)
    bw, bh = Inches(1.45), Inches(0.62)
    X = [M_L + i * Inches(1.72) for i in range(7)]
    items = [("plan_outline", VIOLET, True), ("review_\noutline ⏸", AMBER, False), (None, None, None),
             ("assemble", CYAN, False), ("edit", VIOLET, True), ("sign_off ⏸", AMBER, False), ("publish", MINT, False)]
    for i, (t, acc, llm) in enumerate(items):
        if t:
            diag_box(s, X[i], y0, bw, bh, t, accent=acc, fill=PANEL_HI if llm else PANEL, size=Pt(11))
    for k in range(3):
        yy = y0 - Inches(0.75) + k * Inches(0.75)
        diag_box(s, X[2], yy, bw, Inches(0.5), "write_section", accent=MINT, fill=PANEL_HI, size=Pt(10))
        arrow(s, X[1] + bw, y0 + bh // 2, X[2], yy + Inches(0.25), color=STROKE_HI)
        arrow(s, X[2] + bw, yy + Inches(0.25), X[3], y0 + bh // 2, color=STROKE_HI)
    label(s, X[2], y0 + Inches(1.3), bw, "Send × N", color=MINT, size=Pt(11), bold=True)
    arrow(s, X[0] + bw, y0 + bh // 2, X[1], y0 + bh // 2, color=STROKE_HI)
    for i in (3, 4, 5):
        arrow(s, X[i] + bw, y0 + bh // 2, X[i + 1], y0 + bh // 2, color=MINT if i == 5 else STROKE_HI)
    elbow_arrow(s, [(X[5] + bw // 2, y0 + bh), (X[5] + bw // 2, y0 + Inches(1.2)),
                    (X[4] + bw // 2, y0 + Inches(1.2)), (X[4] + bw // 2, y0 + bh)], color=AMBER)
    label(s, X[4], y0 + Inches(1.25), bw * 2 + Inches(0.3), "changes requested (max 2)", color=AMBER, size=Pt(10))
    xs, w = cols(3, gap=Inches(0.3))
    for x, (head, body, acc) in zip(xs, [
        ("each write_section", "is the Part 2 subgraph: research → write → fact-check", MINT),
        ("assemble waits", "runs once, after every parallel copy has finished", CYAN),
        ("publish is last", "the only side effect, in its own node, after both pauses", CORAL),
    ]):
        card(s, x, BODY_Y + Inches(2.55), w, Inches(1.2), head, body, accent=acc)
    notes(s, """
BLOG GRAPH (10 min). The steps are known, so it's a workflow — Session 1's rule. The parts
that vary use today's tools: Send for however many sections the outline has, and the section
subgraph for each one. Humans sit at the two points where judgement is cheapest: the outline
and the final sign-off.
""")


def s46_blog_run(deck):
    s = deck.slide()
    title(s, "The run", eyebrow_text="Part 4 · live", accent=CORAL)
    code_block(s, M_L, BODY_Y + Inches(0.0), CONTENT_W, Inches(2.5), [
        "· plan_outline                                   ⏸ approve the outline  (3 sections)",
        "· outline edited by human                        + \"What you need to do\"",
        "· write_section 1: 1 draft(s), 0 unsupported claim(s) left",
        "· write_section 2 · 3 · 4: same                  (in parallel)",
        "· assemble  · edit                               ⏸ sign off to publish",
        "· changes requested by human                     \"open with the apology… under 400 words\"",
        "· edit (with human notes)                        ⏸ sign off to publish",
        "· signed off by human  · publish                 ✅ blog/orbit-firmware-2-3-1.md  (249 words)",
    ], size=Pt(11))
    xs, w = cols(3, gap=Inches(0.3))
    for x, (head, body, acc) in zip(xs, [
        ("human edit 1", "added a section the planner missed: what customers should actually do", AMBER),
        ("fact-check", "all 4 sections passed on the first draft, each citing 3 KB articles", MINT),
        ("human edit 2", "open with the apology, under 400 words — done, and more (next slides)", AMBER),
    ]):
        card(s, x, BODY_Y + Inches(2.75), w, Inches(1.25), head, body, accent=acc)
    notes(s, """
RUN (15 min). Walk the log with the notebook open. The edit at the outline stage is the
cheapest change in the whole pipeline: one line of the outline instead of rewriting a post.
""")


def s47_repeats(deck):
    s = deck.slide()
    title(s, "Parallel writers can't see each other", eyebrow_text="Part 4 · the price of parallelism",
          accent=AMBER)
    xs, w = cols(3, gap=Inches(0.3))
    for x, (head, quote) in zip(xs, [
        ("section 2 · what it fixes", "“…you can also update manually through the app under Settings > Firmware.”"),
        ("section 3 · how to update", "“…open the Orbit app, go to Settings, then Firmware, and follow the prompts.”"),
        ("section 4 · what to do", "“…you can also update manually through the app by opening it, going to Settings, then Firmware…”"),
    ]):
        rect(s, x, BODY_Y + Inches(0.15), w, Inches(1.9), fill=PANEL, line=AMBER)
        label(s, x + Inches(0.25), BODY_Y + Inches(0.35), w - Inches(0.5), head.upper(), color=AMBER,
              size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
        _, tf = textbox(s, x + Inches(0.25), BODY_Y + Inches(0.75), w - Inches(0.5), Inches(1.2))
        write(tf, quote, size=SZ_BODY_SM, color=TEXT, italic=True, space_after=0)
    bullets(s, M_L, BODY_Y + Inches(2.4), CONTENT_W, [
        "Each writer got one brief and three sources. None knew what the others were writing.",
        "Fix upstream: the planner writes briefs that say what NOT to cover (exercise 6).",
        "Fix downstream: the editor is told to cut anything said twice.",
    ], accent=AMBER, size=SZ_BODY_SM, step=Inches(0.42))
    band(s, BODY_Y + Inches(3.8), "Speed from parallelism is real. So is the coordination cost — plan for it.",
         accent=AMBER, h=Inches(0.55))
    notes(s, """
REPEATS (6 min). Real output from the saved run: three sections each explain how to update.
The same trade-off every engineering team knows: parallel work needs clear interfaces.
""")


def s48_dropped(deck):
    s = deck.slide()
    title(s, "The editor deleted the human's section", eyebrow_text="Part 4 · trust, but verify", accent=CORAL)
    badge(s, W - M_R - Inches(1.6), Inches(0.66), "photograph this", color=CORAL)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.05), w, Inches(1.9), [
        "✓ kept      Background: The Overheating Incident",
        "✓ kept      What Firmware 2.3.1 Fixes",
        "✓ kept      How to Update Your Orbit",
        "✗ MISSING   What you need to do   ← the human added it",
    ], size=Pt(11))
    bullets(s, xs[1], BODY_Y + Inches(0.15), w, [
        "Asked for \"under 400 words\", and allowed to \"remove things\", the editor dropped a whole section.",
        "The sign-off approved it — in the notebook it's a scripted cell, not a careful reader.",
        "Published: 249 words, 3 of the 4 approved sections.",
    ], accent=CORAL, size=SZ_BODY_SM, step=Inches(0.62))
    xs3, w3 = cols(2, gap=Inches(0.5))
    card(s, xs3[0], BODY_Y + Inches(2.3), w3, Inches(1.2), "least power",
         "Don't let a step undo a human decision: keep every section, shorten inside them.", accent=AMBER)
    card(s, xs3[1], BODY_Y + Inches(2.3), w3, Inches(1.2), "check it in code",
         "\"Every approved heading is still there\" is a rule. Put it in a node before sign_off (exercise 7).",
         accent=MINT)
    band(s, BODY_Y + Inches(3.75), "A human approval is only as good as what enforces it afterwards.",
         accent=CORAL, h=Inches(0.55))
    notes(s, """
DROPPED (8 min). Real output from the saved run, found while checking the published file.
The human's one edit at the outline stage — the cheapest, most valuable change in the
pipeline — was silently undone two steps later by a model following a word limit.

This connects to Session 2's "tests pass, code is bad": an agent optimises for the checks it
has. If nothing checks that human decisions survive, they may not.
""")


def s49_arc(deck):
    s = deck.slide()
    title(s, "Four weeks, one loop", eyebrow_text="Weeks 10–13", accent=AMBER)
    y = table(s, M_L, BODY_Y + Inches(0.05), CONTENT_W,
              ["", "Week 10", "Week 11", "Week 12", "Week 13"],
              [["Built with", "a while loop", "OpenAI Agents SDK", "LangChain", "LangGraph"],
               ["You controlled", "everything", "instructions, tools, guards", "parts and middleware", "the graph itself"],
               ["Human in the loop", "input()", "needs_approval", "HITL middleware", "interrupt + Command"],
               ["Many agents", "—", "handoffs, as_tool", "—", "Send, subgraphs, supervisor"]],
              col_ratios=[1.15, 0.9, 1.1, 1.1, 1.2], row_h=Inches(0.55), accent=AMBER, size=Pt(12))
    bullets(s, M_L, y + Inches(0.3), CONTENT_W, [
        "Next frontier, same loop: computer-use agents — screenshot in, mouse and keyboard out. Budgets and "
        "human sign-off matter even more when the tool is a real screen.",
    ], accent=AMBER, size=SZ_BODY_SM, step=Inches(0.5))
    notes(s, """
ARC (5 min). Close the four-week block. Everything since Week 10 is the same observe-decide-act
loop with more of it made explicit. Frameworks change; the questions don't: who decides the
next step, what's the budget, where does a human look, what checks the work.
""")


def s50_takeaways(deck):
    s = deck.slide()
    title(s, "What you take forward", eyebrow_text="Wrap", accent=MINT)
    bullets(s, M_L + Inches(0.2), BODY_Y + Inches(0.15), CONTENT_W - Inches(0.4), [
        "Send fans a step out into as many copies as the data needs; a reducer gathers them.",
        "A subgraph is a unit you test once and reuse — here, research → write → fact-check.",
        "A supervisor routes when the order isn't known. It costs a call per step and holds the budget.",
        "Know the steps? Draw a workflow. Put models inside nodes, not in charge of the path.",
        "Humans at the outline and the sign-off — and code that checks their decisions survive.",
    ], accent=MINT, size=SZ_BODY, step=Inches(0.62))
    band(s, BODY_Y + Inches(3.55), "Checkers, budgets and a human before anything irreversible — in every framework.",
         accent=MINT, h=Inches(0.6))
    notes(s, "WRAP (3 min).")


def s51_qna(deck):
    qna(deck, ["03_multi_agent_teams.ipynb — rerun it; then try exercise 4, the blog team as a supervisor.",
               "All three Week 13 notebooks run on their own; each starts with the same setup cell."],
        ["“How many agents is too many?”", "“Can workers talk to each other directly?”",
         "“Supervisor or workflow for my project?”"], VIOLET)
