"""Week 13 · Session 2 — pause, persist, repair."""

from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

from theme import (AMBER, BG_DEEP, CORAL, CYAN, MINT, PANEL, PANEL_HI, STROKE, STROKE_HI, TEXT,
                   TEXT_DIM, TEXT_MUTE, VIOLET, BODY_Y, CONTENT_W, M_L, M_R, W,
                   SZ_BODY, SZ_BODY_SM, SZ_EYEBROW,
                   arrow, badge, card, code_block, cols, diag_box, elbow_arrow, label, rect, seq_diagram,
                   table, textbox, title, write, notes)
from common import band, bullets, divider, qna, title_slide
from slides_s1 import agenda


def s18_title(deck):
    s = title_slide(deck, "Week 13  ·  Session 2", "Pause, persist, repair",
                    "Humans in the loop, and agents that fix their own work",
                    ["interrupt(), durable checkpoints, approve / edit / reject.",
                     "Project: a code agent that runs hidden tests and debugs itself."], AMBER)
    notes(s, """
OPEN (2 min). Session 1's graphs ran start to finish on their own. Today they stop and wait
for a person, survive a restart while they wait, and loop on their own mistakes until
something real (tests) says they're done.
""")


def s19_agenda(deck):
    agenda(deck, "Two and a half hours", [
        ("0:00", "Three things real systems need", "10 min", "Pause, persist, repair", AMBER),
        ("0:10", "interrupt()", "25 min", "The pause button, and its one surprise", AMBER),
        ("0:35", "Approve · edit · reject", "25 min", "HumanInTheLoopMiddleware, by hand", VIOLET),
        ("1:00", "Persistence", "20 min", "A pause that survives a restart", CYAN),
        ("1:20", "Break", "15 min", "", TEXT_MUTE),
        ("1:35", "Project: code agent", "45 min", "Plan review, hidden tests, debug loop", CORAL),
        ("2:20", "Wrap", "10 min", "Where the human is cheapest", MINT),
    ], AMBER)


def s20_three(deck):
    s = deck.slide()
    title(s, "Three things a real agent needs", eyebrow_text="Why today", accent=AMBER)
    xs, w = cols(3, gap=Inches(0.3))
    for x, (head, what, piece, before, acc) in zip(xs, [
        ("Pause", "stop mid-run, show a human something, continue with their answer",
         "interrupt()  +  Command(resume=…)", "W10 input() · W11 RunState · W12 middleware", AMBER),
        ("Persist", "the pause survives a restart, a deploy, a weekend",
         "a durable checkpointer", "W12 InMemorySaver — lost on restart", CYAN),
        ("Repair", "check the work against something real, and try again",
         "a back-edge with a budget", "W10 LLM-as-judge — now it's a loop", CORAL),
    ]):
        rect(s, x, BODY_Y + Inches(0.15), w, Inches(3.3), fill=PANEL, line=acc)
        _, tf = textbox(s, x + Inches(0.3), BODY_Y + Inches(0.4), w - Inches(0.6), Inches(0.5))
        write(tf, head, size=Pt(24), color=acc, bold=True, space_after=0)
        _, tf = textbox(s, x + Inches(0.3), BODY_Y + Inches(1.05), w - Inches(0.6), Inches(0.9))
        write(tf, what, size=SZ_BODY_SM, color=TEXT, space_after=0)
        label(s, x + Inches(0.3), BODY_Y + Inches(2.05), w - Inches(0.6), piece, color=acc, size=Pt(12),
              align=PP_ALIGN.LEFT, bold=True, h=Inches(0.5))
        label(s, x + Inches(0.3), BODY_Y + Inches(2.7), w - Inches(0.6), before, color=TEXT_MUTE, size=Pt(11),
              align=PP_ALIGN.LEFT, h=Inches(0.5))
    band(s, BODY_Y + Inches(3.75), "You've used all three through a framework. Today you build the mechanism.",
         accent=AMBER, h=Inches(0.6))
    notes(s, "THREE THINGS (5 min). The grey line on each card is where they met it before.")


def s21_div_pause(deck):
    s = divider(deck, "01", "Pause · 50 minutes", "interrupt() and approvals",
                "Notebook Parts 1 and 2.", accent=AMBER)
    notes(s, "TRANSITION. Open 02_human_in_the_loop.ipynb.")


def s22_interrupt(deck):
    s = deck.slide()
    title(s, "Park the run now. Resume it later.", eyebrow_text="Part 1 · the pause button",
          accent=AMBER)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.05), w, Inches(3.3), [
        "def manager_approval(r):",
        "    answer = interrupt({\"question\": \"Approve?\",",
        "                        \"amount_inr\": r[\"amount_inr\"]})",
        "    return {\"decision\": answer}",
        "",
        "g = b.compile(checkpointer=InMemorySaver())",
        "out = g.invoke({...}, cfg)",
        "out[\"__interrupt__\"][0].value   # the payload",
        "",
        "# minutes or days later:",
        "g.invoke(Command(resume=\"yes\"), cfg)",
    ], size=Pt(10.5))
    seq_diagram(s, xs[1], BODY_Y + Inches(0.05), w, Inches(3.3),
                [("your code", CYAN), ("graph", AMBER), ("human", MINT)],
                [(0, 1, "invoke(ticket)", "solid"),
                 (1, 0, "__interrupt__: payload", "dashed"),
                 (0, 2, "show it (cell, Slack, web)", "solid"),
                 (2, 0, "\"yes\"", "dashed"),
                 (0, 1, "invoke(Command(resume=\"yes\"))", "solid"),
                 (1, 0, "log: … PAID", "dashed")],
                accent=AMBER, step=Inches(0.42))
    band(s, BODY_Y + Inches(3.65), "Nothing blocks while it waits: no thread, no hanging input(). The state is "
                                   "in the checkpointer.", accent=AMBER, h=Inches(0.6))
    notes(s, """
INTERRUPT (12 min). Live output: paused? True, payload {question, order, amount_inr: 4999},
waiting at ('manager_approval',). Then resume: ['proposed INR 4999', 'manager said: yes', 'PAID'].
A checkpointer is required: the paused graph has to live somewhere.
""")


def s23_rerun(deck):
    s = deck.slide()
    title(s, "Resume reruns the node from the top", eyebrow_text="Part 1 · the one surprise",
          accent=CORAL)
    badge(s, W - M_R - Inches(1.6), Inches(0.66), "photograph this", color=CORAL)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.05), w, Inches(2.2), [
        "def careless_approval(r):",
        "    EMAILS_SENT.append(\"emailed manager\")   # before!",
        "    answer = interrupt({...})",
        "    return {\"decision\": answer}",
    ], size=Pt(11))
    label(s, xs[1], BODY_Y + Inches(0.05), w, "LIVE — AFTER ONE APPROVAL", color=TEXT_MUTE, size=SZ_EYEBROW,
          align=PP_ALIGN.LEFT, bold=True)
    code_block(s, xs[1], BODY_Y + Inches(0.38), w, Inches(1.87), [
        "['emailed manager about N104455',",
        " 'emailed manager about N104455']",
    ], size=Pt(12))
    bullets(s, M_L + Inches(0.1), BODY_Y + Inches(2.6), CONTENT_W, [
        "First run: the node runs up to interrupt() and stops.",
        "Resume: the node runs from its first line again. This time interrupt() returns the answer.",
    ], accent=CORAL, size=SZ_BODY_SM, step=Inches(0.45))
    band(s, BODY_Y + Inches(3.65), "Side effects go after interrupt(), or in their own node. Before it: only "
                                   "code that is safe to repeat.", accent=CORAL, h=Inches(0.6))
    notes(s, """
RERUN (8 min). The most common interrupt bug. The node doesn't resume mid-function; Python
can't do that across processes. LangGraph replays the node, and interrupt() returns the stored
answer the second time. Paying, emailing, writing to a DB: after the interrupt, or in a node
of their own.
""")


def s24_gate(deck):
    s = deck.slide()
    title(s, "A human gate in front of the risky tool", eyebrow_text="Part 2 · approve · edit · reject",
          accent=VIOLET)
    y0 = BODY_Y + Inches(0.2)
    ax = M_L + Inches(0.2)
    diag_box(s, ax, y0 + Inches(0.8), Inches(1.7), Inches(0.62), "agent", accent=VIOLET, fill=PANEL_HI, size=Pt(12))
    diag_box(s, ax + Inches(2.7), y0, Inches(1.9), Inches(0.62), "human_gate  ⏸", accent=AMBER, size=Pt(12))
    diag_box(s, ax + Inches(2.7), y0 + Inches(1.6), Inches(1.9), Inches(0.62), "tools", accent=CYAN, size=Pt(12))
    arrow(s, ax + Inches(1.7), y0 + Inches(0.95), ax + Inches(2.7), y0 + Inches(0.31), color=AMBER)
    label(s, ax + Inches(0.9), y0 + Inches(0.2), Inches(1.9), "issue_refund", color=AMBER, size=Pt(10))
    arrow(s, ax + Inches(1.7), y0 + Inches(1.27), ax + Inches(2.7), y0 + Inches(1.91), color=CYAN)
    label(s, ax + Inches(0.9), y0 + Inches(1.9), Inches(1.9), "lookup_order", color=CYAN, size=Pt(10))
    arrow(s, ax + Inches(3.65), y0 + Inches(0.62), ax + Inches(3.65), y0 + Inches(1.6), color=MINT)
    label(s, ax + Inches(3.75), y0 + Inches(0.95), Inches(1.4), "approve / edit", color=MINT, size=Pt(10),
          align=PP_ALIGN.LEFT)
    tx = M_L + Inches(5.9)
    y = table(s, tx, BODY_Y + Inches(0.05), CONTENT_W - Inches(5.9),
              ["Case", "Asked", "Human", "Paid"],
              [["A · duplicate", "INR 4999", "approve", "INR 4999"],
               ["B · scratch", "INR 3999", "edit → 500", "INR 500"],
               ["C · day 20", "INR 2499", "reject + reason", "nothing"]],
              col_ratios=[1.3, 0.9, 1.0, 0.9], row_h=Inches(0.55), accent=VIOLET, size=Pt(11))
    code_block(s, tx, y + Inches(0.2), CONTENT_W - Inches(5.9), Inches(0.9), [
        "C → \"…cannot be approved as it is outside the 7-day",
        "     return window. …repair or replacement under warranty.\"",
    ], size=Pt(10))
    band(s, BODY_Y + Inches(3.65), "The ledger is the proof: the risky tool ran only after a yes, with the "
                                   "human's arguments.", accent=VIOLET, h=Inches(0.6))
    notes(s, """
GATE (12 min). The route after agent sends only issue_refund calls to the gate; lookup_order
runs freely. parallel_tool_calls=False so there's one decision per pause.

Rehearsal lesson: the first prompt said "a human approves every refund", and in case C the
model told the customer the refund was "pending approval" without calling the tool at all,
so there was nothing to reject. The fix was in the prompt: "don't judge eligibility yourself;
a reviewer checks every issue_refund call, and you'll see their decision as the tool's result."
""")


def s25_command(deck):
    s = deck.slide()
    title(s, "The gate is fifteen lines", eyebrow_text="Part 2 · Command(goto, update)", accent=VIOLET)
    code_block(s, M_L, BODY_Y - Inches(0.05), CONTENT_W, Inches(3.75), [
        "def human_gate(state) -> Command[Literal[\"tools\", \"agent\"]]:",
        "    last = state[\"messages\"][-1]; call = last.tool_calls[0]",
        "    decision = interrupt({\"tool\": call[\"name\"], \"args\": call[\"args\"]})",
        "",
        "    if decision[\"type\"] == \"approve\":",
        "        return Command(goto=\"tools\")",
        "    if decision[\"type\"] == \"edit\":        # same id -> add_messages REPLACES the call",
        "        edited = AIMessage(content=last.content, id=last.id,",
        "                           tool_calls=[{**call, \"args\": decision[\"args\"]}])",
        "        return Command(goto=\"tools\", update={\"messages\": [edited]})",
        "    refusal = ToolMessage(f\"A human reviewer REJECTED this refund: {decision['message']}\",",
        "                          tool_call_id=call[\"id\"])       # the model hears why",
        "    return Command(goto=\"agent\", update={\"messages\": [refusal]})",
    ], size=Pt(10.5))
    band(s, BODY_Y + Inches(3.9), "Command = choose the next node and update state, in one return.",
         accent=VIOLET, h=Inches(0.6))
    notes(s, """
COMMAND (8 min). This is what HumanInTheLoopMiddleware did inside, last week. Now that you
own it you can change it: two approvers above INR 10,000, auto-approve under INR 100, route
rejections to a different agent.
""")


def s26_persist(deck):
    s = deck.slide()
    title(s, "A pause that survives a restart", eyebrow_text="Part 3 · persistence", accent=CYAN)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.05), w, Inches(3.3), [
        "conn = sqlite3.connect(\"support_checkpoints.db\")",
        "g = build_support(SqliteSaver(conn))",
        "turn(g, \"D\", \"charged twice, refund please\")  # ⏸",
        "",
        "conn.close(); del g       # \"restart\"",
        "",
        "conn = sqlite3.connect(\"support_checkpoints.db\")",
        "g = build_support(SqliteSaver(conn))",
        "g.get_state(cfg).next     # ('human_gate',)",
        "turn(g, \"D\", resume={\"type\": \"approve\"})",
    ], size=Pt(10.5))
    y = table(s, xs[1], BODY_Y + Inches(0.05), w,
              ["Checkpointer", "Lives in", "Use for"],
              [["InMemorySaver", "this process", "notebooks, tests"],
               ["SqliteSaver", "a file", "one machine, demos"],
               ["PostgresSaver", "a database", "production"]],
              col_ratios=[1.1, 0.9, 1.1], row_h=Inches(0.52), accent=CYAN, size=Pt(12))
    label(s, xs[1], y + Inches(0.25), w, "LIVE — AFTER THE \"RESTART\"", color=TEXT_MUTE, size=SZ_EYEBROW,
          align=PP_ALIGN.LEFT, bold=True)
    code_block(s, xs[1], y + Inches(0.55), w, Inches(0.75), [
        "thread D: waiting at ('human_gate',)",
        "💬 I have processed a refund of INR 4999…",
    ], size=Pt(10.5))
    band(s, BODY_Y + Inches(3.65), "Same interface, different storage. The thread_id becomes your ticket or "
                                   "job id.", accent=CYAN, h=Inches(0.6))
    notes(s, """
PERSISTENCE (15 min). The approvals-inbox cell lists every thread parked at a pause, straight
from the checkpointer: the backend of an approvals page (exercise 5). If there's time, really
restart the kernel between the two cells.
""")


def s27_div_project(deck):
    s = divider(deck, "02", "Project · 45 minutes", "A code agent that repairs itself",
                "The model doesn't decide it's done. The tests do.", accent=CORAL)
    notes(s, "TRANSITION. Notebook Part 4.")


def s28_ticket(deck):
    s = deck.slide()
    title(s, "A real ticket is vague. The tests are the spec.", eyebrow_text="Part 4 · the task", accent=CORAL)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.05), w, Inches(3.3), [
        "NIM-482: add delivery_window(city,",
        "    ordered_at, express=False)",
        "",
        "Metros 1-3 days, north-east 7-10,",
        "everywhere else 3-5.",
        "Business days only - no Sundays or",
        "warehouse holidays (2026-10-02, 2026-11-09).",
        "Orders after 6 pm go out the next day.",
        "Express halves the time; metros only.",
    ], size=Pt(11))
    label(s, xs[1], BODY_Y + Inches(0.05), w, "WHAT THE TICKET DOESN'T SAY", color=CORAL, size=SZ_EYEBROW,
          align=PP_ALIGN.LEFT, bold=True)
    bullets(s, xs[1], BODY_Y + Inches(0.45), w, [
        "Is 18:00 \"after 6 pm\"?",
        "Does \"1 day\" mean tomorrow?",
        "Half of 3 days: round up or down?",
        "Express to Pune: error, or ignore it?",
        "Saturday night + Sunday + a holiday Monday?",
    ], accent=CORAL, size=SZ_BODY_SM, step=Inches(0.5))
    band(s, BODY_Y + Inches(3.65), "13 hidden QA tests settle every question. The agent sees only which calls "
                                   "failed, like CI output.", accent=CORAL, h=Inches(0.6))
    notes(s, """
TICKET (5 min). Rehearsal finding worth telling: with a fully specified ticket, even
gpt-4.1-nano passed all tests first time, and the repair loop never ran. Real tickets are
vague; that's when the loop earns its keep.
""")


def s29_graph(deck):
    s = deck.slide()
    title(s, "Two pauses, two bounded loops", eyebrow_text="Part 4 · the graph", accent=CORAL)
    y0 = BODY_Y + Inches(0.15)
    bw, bh = Inches(1.55), Inches(0.62)
    X = [M_L + i * Inches(1.95) for i in range(6)]
    top = [("make_plan", VIOLET, True), ("review_plan ⏸", AMBER, False), ("write_code", VIOLET, True),
           ("check_code\n(AST)", CYAN, False), ("run_tests\n(hidden)", CYAN, False), ("ship", MINT, False)]
    for i, (t, acc, llm) in enumerate(top):
        diag_box(s, X[i], y0, bw, bh, t, accent=acc, fill=PANEL_HI if llm else PANEL, size=Pt(11))
        if i < 5:
            arrow(s, X[i] + bw, y0 + bh // 2, X[i + 1], y0 + bh // 2,
                  color=MINT if i == 4 else STROKE_HI)
    label(s, X[4] + bw - Inches(0.1), y0 - Inches(0.28), Inches(0.9), "all pass", color=MINT, size=Pt(10))
    elbow_arrow(s, [(X[1] + bw // 2, y0), (X[1] + bw // 2, y0 - Inches(0.3)), (X[0] + bw // 2, y0 - Inches(0.3)),
                    (X[0] + bw // 2, y0)], color=AMBER)
    label(s, X[0] + Inches(0.4), y0 - Inches(0.55), Inches(2.2), "sent back", color=AMBER, size=Pt(10))
    yd = y0 + Inches(1.5)
    diag_box(s, X[3], yd, bw, bh, "debug", accent=VIOLET, fill=PANEL_HI, size=Pt(11))
    diag_box(s, X[4], yd + Inches(1.3), bw, bh, "ask_human ⏸", accent=AMBER, size=Pt(11))
    diag_box(s, X[5], yd + Inches(1.3), bw, bh, "give_up", accent=TEXT_MUTE, size=Pt(11))
    arrow(s, X[4] + bw // 2, y0 + bh, X[3] + bw, yd + bh // 2, color=CORAL)
    label(s, X[4] + bw // 2 + Inches(0.05), y0 + Inches(0.8), Inches(1.9), "fail, attempts < 3", color=CORAL,
          size=Pt(10), align=PP_ALIGN.LEFT)
    arrow(s, X[3] + bw // 2, yd, X[3] + bw // 2, y0 + bh, color=CORAL)
    arrow(s, X[4] + bw - Inches(0.3), y0 + bh, X[4] + bw - Inches(0.3), yd + Inches(1.3), color=AMBER)
    label(s, X[4] + bw - Inches(0.2), yd + Inches(0.6), Inches(1.6), "budget spent", color=AMBER, size=Pt(10),
          align=PP_ALIGN.LEFT)
    arrow(s, X[4], yd + Inches(1.3) + bh // 2, X[3] + bw // 2, yd + bh, color=AMBER, dashed=True)
    label(s, X[2], yd + Inches(1.35), Inches(1.9), "hint → +2 attempts", color=AMBER, size=Pt(10))
    arrow(s, X[4] + bw, yd + Inches(1.3) + bh // 2, X[5], yd + Inches(1.3) + bh // 2, color=TEXT_MUTE)
    label(s, X[5], yd + Inches(1.3) + bh + Inches(0.05), bw, "hints spent", color=TEXT_MUTE, size=Pt(10))
    bullets(s, M_L, yd + Inches(0.05), Inches(4.0), [
        "violet = model, the rest is code",
        "unsafe code never reaches run_tests",
        "the human has a budget too",
    ], accent=CORAL, size=SZ_BODY_SM, step=Inches(0.42))
    notes(s, """
GRAPH (12 min). Walk the happy path along the top first, then the two loops.
Loop 1: check_code → run_tests → debug → check_code, bounded by max_attempts (3).
Loop 2: ask_human → debug, bounded by MAX_HINTS (2). Rehearsal: with an unbounded human loop
and gpt-4.1-nano as the coder, the prototype asked for help forever. Every loop needs a budget,
including the one with a person in it.
Everything is checkpointed to code_agent.db: you can stop at either pause and resume tomorrow.
""")


def s30_safety(deck):
    s = deck.slide()
    title(s, "Running code a model wrote", eyebrow_text="Part 4 · the riskiest cell in the course",
          accent=CORAL)
    xs, w = cols(3, gap=Inches(0.3))
    for x, (n, head, body, acc) in zip(xs, [
        ("1", "Human approves the plan", "before any code exists — the cheapest place to catch a misunderstanding", AMBER),
        ("2", "Static check (ast)", "imports only from an allow-list; no open, exec, eval, __import__", CYAN),
        ("3", "Separate process", "throwaway folder, python -I, killed after 10 seconds", MINT),
    ]):
        rect(s, x, BODY_Y + Inches(0.15), w, Inches(2.4), fill=PANEL, line=acc)
        _, tf = textbox(s, x + Inches(0.3), BODY_Y + Inches(0.35), w - Inches(0.6), Inches(0.5))
        write(tf, n, size=Pt(28), color=acc, bold=True, space_after=0)
        label(s, x + Inches(0.3), BODY_Y + Inches(1.0), w - Inches(0.6), head, color=TEXT, size=Pt(15),
              align=PP_ALIGN.LEFT, bold=True, h=Inches(0.4))
        _, tf = textbox(s, x + Inches(0.3), BODY_Y + Inches(1.45), w - Inches(0.6), Inches(1.0))
        write(tf, body, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
    band(s, BODY_Y + Inches(2.9), "This is NOT a sandbox. In production: a container or hosted sandbox, no "
                                  "network, no secrets.", accent=CORAL, h=Inches(0.6))
    label(s, M_L, BODY_Y + Inches(3.7), CONTENT_W, "The graph doesn't change — only run_hidden_tests does.",
          color=TEXT_MUTE, size=Pt(12), italic=True)
    notes(s, "SAFETY (5 min). Be blunt that a subprocess with a timeout is a speed bump, not a wall.")


def s31_run(deck):
    s = deck.slide()
    title(s, "The tests decide when it's done", eyebrow_text="Part 4 · live run", accent=CORAL)
    runs = [("run 1", 10, CORAL), ("run 2", 12, AMBER), ("run 3", 13, MINT)]
    y0 = BODY_Y + Inches(0.2)
    full = Inches(7.2)
    for i, (name, n, acc) in enumerate(runs):
        y = y0 + i * Inches(0.75)
        label(s, M_L, y + Inches(0.1), Inches(1.0), name, color=TEXT_DIM, size=Pt(13), align=PP_ALIGN.LEFT, bold=True)
        rect(s, M_L + Inches(1.1), y, full, Inches(0.46), fill=PANEL, line=STROKE)
        rect(s, M_L + Inches(1.1), y, int(full * n / 13), Inches(0.46), fill=acc, line=None)
        label(s, M_L + Inches(8.5), y + Inches(0.1), Inches(1.4), f"{n}/13 passed", color=acc, size=Pt(13),
              align=PP_ALIGN.LEFT, bold=True)
    label(s, M_L + Inches(10.0), y0 + Inches(0.1), Inches(2.0), "write_code", color=TEXT_MUTE, size=Pt(11),
          align=PP_ALIGN.LEFT)
    label(s, M_L + Inches(10.0), y0 + Inches(0.85), Inches(2.0), "↳ debug", color=TEXT_MUTE, size=Pt(11),
          align=PP_ALIGN.LEFT)
    label(s, M_L + Inches(10.0), y0 + Inches(1.6), Inches(2.0), "↳ debug → ship", color=TEXT_MUTE, size=Pt(11),
          align=PP_ALIGN.LEFT)
    xs, w = cols(2, gap=Inches(0.5))
    card(s, xs[0], y0 + Inches(2.45), w, Inches(1.25), "saved run",
         "Plan approved as-is. Failed 3 tests, then 1, then none. No human needed.", accent=MINT)
    card(s, xs[1], y0 + Inches(2.45), w, Inches(1.25), "rehearsals",
         "Every first attempt failed. About half the runs got stuck and asked for a hint.", accent=AMBER)
    notes(s, """
RUN (10 min). Runs differ even at temperature 0, because the plan differs. The saved notebook
run: 10/13 → 12/13 → 13/13. In rehearsal, 3 of 6 runs stopped at ask_human; a generic hint
("take each failing call literally, find the rule it pins down") got them through.
If your live run stops for help, read the failures out loud and write the hint with the room.
""")


def s32_not_good(deck):
    s = deck.slide()
    title(s, "13/13 tests pass. Would you merge it?", eyebrow_text="Part 4 · what the tests can't see",
          accent=CORAL)
    badge(s, W - M_R - Inches(1.6), Inches(0.66), "photograph this", color=CORAL)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.05), w, Inches(3.3), [
        "def delivery_window(city, ordered_at, ...):",
        "    ...  # 60 lines, the first attempt",
        "    # Fix: For orders placed exactly at 18:00...",
        "    # But we already parsed dt and set start_date",
        "    # Actually, we can fix by changing the cutoff",
        "    # Actually, let's do it once at the start:",
        "",
        "def delivery_window(city, ordered_at, ...):",
        "    ...  # the real one silently replaces it",
        "    if dt.hour > 18 or (dt.hour == 18 and",
        "        dt.minute > 0) or (dt.hour == 18 and",
        "        dt.minute == 0):",
    ], size=Pt(10.5))
    bullets(s, xs[1], BODY_Y + Inches(0.2), w, [
        "The shipped module in the saved run: 142 lines, two definitions of the same function.",
        "Python allows it. The tests can't see it. A reviewer rejects it in seconds.",
        "Tests say it's correct. They don't say it's mergeable.",
        "Fix: one more gate before ship — a static rule, an LLM reviewer, or a person (exercise 6).",
    ], accent=CORAL, size=SZ_BODY_SM, step=Inches(0.72))
    band(s, BODY_Y + Inches(3.65), "An agent optimises for whatever check you give it. Give it the checks you "
                                   "actually care about.", accent=CORAL, h=Inches(0.6))
    notes(s, """
NOT GOOD (8 min). Real output from the saved run. The debug node was told to "reply with the
complete corrected module", and it did — with its whole thought process left in, and a
second definition appended. Every test passed.

This is Goodhart's law for agents. It's also why the course keeps coming back to evaluation:
the loop is only as good as what closes it.
""")


def s33_takeaways(deck):
    s = deck.slide()
    title(s, "What you take forward", eyebrow_text="Wrap", accent=MINT)
    bullets(s, M_L + Inches(0.2), BODY_Y + Inches(0.15), CONTENT_W - Inches(0.4), [
        "interrupt() pauses a node; Command(resume=…) continues it. The node reruns from the top.",
        "Approve / edit / reject is ~15 lines: Command(goto, update) plus replace-by-id.",
        "A durable checkpointer turns a pause into something that survives restarts.",
        "A repair loop needs a real check, a budget, and an escalation path — which has a budget too.",
        "Put the human where they're cheapest: seconds on a plan beat an hour on bad code.",
    ], accent=MINT, size=SZ_BODY, step=Inches(0.62))
    band(s, BODY_Y + Inches(3.55), "Next session: more than one agent — a supervisor, a team, and work fanned "
                                   "out in parallel.", accent=MINT, h=Inches(0.6))
    notes(s, "WRAP (3 min).")


def s34_qna(deck):
    qna(deck, ["02_human_in_the_loop.ipynb — rerun it; your run will take a different path.",
               "Exercise 1 first: review the plan properly and count the test runs you save."],
        ["“How do I show interrupts in a web app?”", "“Can the agent write the tests too?”",
         "“What sandbox should I use in production?”"], AMBER)

