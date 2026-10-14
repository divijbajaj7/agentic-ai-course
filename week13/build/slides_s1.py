"""Week 13 · Session 1 — LangGraph: drawing the loop yourself."""

from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

from theme import (AMBER, BG_DEEP, CORAL, CYAN, MINT, PANEL, PANEL_HI, STROKE, STROKE_HI, TEXT,
                   TEXT_DIM, TEXT_MUTE, VIOLET, BODY_Y, CONTENT_W, FONT_MONO, M_L, M_R, W,
                   SZ_BODY, SZ_BODY_SM, SZ_EYEBROW,
                   arrow, badge, code_block, cols, diag_box, elbow_arrow, label, rect, table,
                   textbox, title, write, notes, _fill, _line)
from common import band, bullets, divider, qna, title_slide


def agenda(deck, heading, items, accent):
    s = deck.slide()
    title(s, heading, eyebrow_text="Agenda", accent=accent)
    y = BODY_Y - Inches(0.08)
    for t, name, mins, blurb, acc in items:
        rect(s, M_L, y, CONTENT_W, Inches(0.62), fill=PANEL, line=STROKE)
        b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, M_L, y, Pt(3), Inches(0.62))
        _fill(b, acc); _line(b, None); b.shadow.inherit = False
        label(s, M_L + Inches(0.26), y + Inches(0.19), Inches(0.8), t, color=acc, size=SZ_BODY_SM,
              align=PP_ALIGN.LEFT, bold=True)
        _, tf = textbox(s, M_L + Inches(1.2), y + Inches(0.17), Inches(3.8), Inches(0.32))
        write(tf, name, size=SZ_BODY, color=TEXT, bold=True, space_after=0)
        _, tf = textbox(s, M_L + Inches(5.0), y + Inches(0.19), Inches(1.0), Inches(0.3))
        write(tf, mins, size=SZ_BODY_SM, color=acc, font=FONT_MONO, space_after=0)
        _, tf = textbox(s, M_L + Inches(6.1), y + Inches(0.19), CONTENT_W - Inches(6.3), Inches(0.32))
        write(tf, blurb, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
        y += Inches(0.7)
    return s


def s01_title(deck):
    s = title_slide(deck, "Week 13  ·  Session 1", "LangGraph",
                    "Drawing the loop yourself",
                    ["State, nodes, edges, checkpoints — and time travel.",
                     "Project: a support-ticket router where the order of steps is policy."], MINT)
    notes(s, """
OPEN (2 min). All of last week, create_agent was quietly a graph. This week we draw our own.
Session 1: the four parts and a router. Session 2: humans in the loop, persistence, and a
code agent that repairs itself. Session 3: teams of agents.
""")


def s02_arc(deck):
    s = deck.slide()
    title(s, "The same four ideas, four weeks running", eyebrow_text="The arc", accent=MINT)
    y = table(s, M_L, BODY_Y + Inches(0.05), CONTENT_W,
              ["", "Week 10 · by hand", "Week 11 · Agents SDK", "Week 12 · LangChain", "Week 13 · LangGraph"],
              [["The loop", "while loop", "Runner", "create_agent", "you draw it"],
               ["Deciding", "if statements", "handoffs", "middleware", "conditional edges"],
               ["Memory", "messages list", "Session", "checkpointer", "state + checkpointer"],
               ["Pausing", "input()", "RunState", "Command(resume=…)", "interrupt + time travel"]],
              col_ratios=[0.8, 1, 1, 1, 1.1], row_h=Inches(0.56), accent=MINT, size=Pt(12))
    band(s, y + Inches(0.3), "LangGraph runs underneath create_agent. This week you draw your own graph.", accent=MINT, h=Inches(0.6))
    notes(s, """
ARC (3 min). Point at the last column. Nothing here is new as an idea; what is new is that
you decide the shape. Remind them that create_agent's checkpointer and Command(resume=...)
from last week were already LangGraph.
""")


def s03_agenda(deck):
    agenda(deck, "Two and a half hours", [
        ("0:00", "Why draw a graph", "10 min", "When the order of steps is policy", MINT),
        ("0:10", "State, nodes, edges", "20 min", "The smallest graph, and reducers", MINT),
        ("0:30", "Branches and loops", "20 min", "Conditional edges, and a budget on every loop", CYAN),
        ("0:50", "create_agent, opened up", "20 min", "agent → tools → agent, by hand", VIOLET),
        ("1:10", "Checkpoints and time travel", "20 min", "History, rewind, branch", AMBER),
        ("1:30", "Break", "15 min", "", TEXT_MUTE),
        ("1:45", "Project: ticket router", "45 min", "Safety check, review loop, policy tests", CORAL),
    ], MINT)


def s04_why(deck):
    s = deck.slide()
    title(s, "Who decides what happens next?", eyebrow_text="Why draw a graph", accent=MINT)
    xs, w = cols(2, gap=Inches(0.5))
    for x, (head, items, accent) in zip(xs, [
        ("The model decides  ·  create_agent", ["the next step depends on what it just found",
                                               "open-ended questions",
                                               "you accept variable paths and cost",
                                               "e.g. last week's data analyst"], VIOLET),
        ("You decide  ·  a graph you draw", ["some steps must ALWAYS happen, in order",
                                             "a safety check, a review, an approval",
                                             "you want to test the path, not just the answer",
                                             "e.g. today's ticket router"], MINT),
    ]):
        rect(s, x, BODY_Y + Inches(0.2), w, Inches(3.1), fill=PANEL, line=accent)
        label(s, x + Inches(0.3), BODY_Y + Inches(0.44), w - Inches(0.6), head, color=accent, size=Pt(17),
              align=PP_ALIGN.LEFT, bold=True, h=Inches(0.4))
        bullets(s, x + Inches(0.34), BODY_Y + Inches(1.05), w - Inches(0.6), items, accent=accent,
                size=SZ_BODY_SM, step=Inches(0.52))
    band(s, BODY_Y + Inches(3.6), "Most real systems mix both: a fixed graph, with a model making the safe choices.", accent=MINT, h=Inches(0.6))
    notes(s, """
WHY (7 min). Callback to Week 11's first guardrail trap: input guardrails ran only on the
first agent of a turn, so a handoff skipped them. In a graph the check is a node on every
path. Nothing can skip it, because the path doesn't exist.
""")


def s05_div_parts(deck):
    s = divider(deck, "01", "The parts · 80 minutes", "State, nodes, edges, checkpoints",
                "Notebook Parts 1–6. No new ideas — just the loop, drawn.", accent=MINT)
    notes(s, "TRANSITION. Open 01_langgraph_basics.ipynb.")


def s06_smallest(deck):
    s = deck.slide()
    title(s, "Build, compile, invoke", eyebrow_text="Part 1 · the smallest graph", accent=MINT)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.05), w, Inches(4.0), [
        "class TicketState(TypedDict):",
        "    text: str",
        "    word_count: int",
        "    shouting: bool",
        "",
        "def measure(state):",
        '    return {"word_count": len(state["text"].split())}',
        "",
        "b = StateGraph(TicketState)",
        'b.add_node("measure", measure)',
        'b.add_node("detect_shouting", detect_shouting)',
        'b.add_edge(START, "measure")',
        'b.add_edge("measure", "detect_shouting")',
        'b.add_edge("detect_shouting", END)',
        "graph = b.compile()",
    ], size=Pt(10.5))
    y = BODY_Y + Inches(0.15)
    bx = xs[1] + Inches(1.2)
    bw = w - Inches(2.4)
    for i, (t, acc) in enumerate([("START", TEXT_MUTE), ("measure", MINT), ("detect_shouting", MINT), ("END", TEXT_MUTE)]):
        diag_box(s, bx, y + i * Inches(0.72), bw, Inches(0.46), t, accent=acc, size=Pt(12))
        if i < 3:
            arrow(s, bx + bw // 2, y + i * Inches(0.72) + Inches(0.46), bx + bw // 2,
                  y + (i + 1) * Inches(0.72), color=STROKE_HI)
    bullets(s, xs[1], BODY_Y + Inches(3.05), w, [
        "State: a typed dict that flows through.",
        "A node returns only the keys it changes.",
        "No LLM here. A graph is control flow.",
    ], accent=MINT, size=SZ_BODY_SM, step=Inches(0.4))
    notes(s, """
SMALLEST GRAPH (8 min). Live output:
{'text': 'MY WATCH IS BURNING HOT', 'word_count': 5, 'shouting': True}
Point out that measure never mentions shouting: nodes return partial updates.
compile() validates the blueprint and returns a Runnable (invoke / stream / batch).
""")


def s07_reducers(deck):
    s = deck.slide()
    title(s, "The list that loses items", eyebrow_text="Part 2 · reducers", accent=MINT)
    badge(s, W - M_R - Inches(1.6), Inches(0.66), "photograph this", color=CORAL)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.05), w, Inches(1.6), [
        "class NoReducer(TypedDict):",
        "    log: list[str]",
        "",
        "class WithReducer(TypedDict):",
        "    log: Annotated[list[str], operator.add]",
    ], size=Pt(11))
    label(s, xs[1], BODY_Y + Inches(0.05), w, "LIVE — START WITH [\"start\"], THEN a, THEN b", color=TEXT_MUTE,
          size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    code_block(s, xs[1], BODY_Y + Inches(0.38), w, Inches(1.27), [
        "NoReducer    -> ['b ran']",
        "WithReducer  -> ['start', 'a ran', 'b ran']",
    ], size=Pt(12))
    y = table(s, M_L, BODY_Y + Inches(2.0), CONTENT_W,
              ["Reducer", "An update does", "Use for"],
              [["(none)", "overwrites the key", "a single value: draft, urgency, outcome"],
               ["operator.add", "appends to the list", "a log, a path, search results"],
               ["add_messages", "appends, or replaces a message with the same id", "chat history (MessagesState)"]],
              col_ratios=[0.8, 1.4, 1.5], row_h=Inches(0.5), accent=MINT, size=Pt(12))
    band(s, y + Inches(0.15), "A list that silently loses items is almost always a missing reducer.",
         accent=CORAL, h=Inches(0.6))
    notes(s, """
REDUCERS (8 min). The most common LangGraph bug. Without a reducer, b's update replaced
everything a wrote. add_messages' replace-by-id behaviour is what makes time travel work in
Part 5, so plant it now.
""")


def s08_loops(deck):
    s = deck.slide()
    title(s, "Every loop needs two exits", eyebrow_text="Part 3 · conditional edges", accent=CYAN)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.05), w, Inches(2.9), [
        'def good_enough(state) -> Literal["write", "__end__"]:',
        '    if len(state["draft"].split()) <= 12:',
        "        return END        # the goal",
        '    if state["attempts"] >= 3:',
        "        return END        # the budget",
        '    return "write"        # loop back',
        "",
        'b.add_conditional_edges("write", good_enough)',
    ], size=Pt(10.5))
    y0 = BODY_Y + Inches(0.3)
    bx, bw = xs[1] + Inches(0.3), Inches(2.0)
    diag_box(s, bx, y0, bw, Inches(0.6), "write\n(LLM)", accent=VIOLET, fill=PANEL_HI, size=Pt(12))
    diag_box(s, bx + Inches(3.0), y0, Inches(1.8), Inches(0.6), "good_enough?", accent=CYAN, size=Pt(12))
    diag_box(s, bx + Inches(3.0), y0 + Inches(1.35), Inches(1.8), Inches(0.5), "END", accent=TEXT_MUTE, size=Pt(12))
    arrow(s, bx + bw, y0 + Inches(0.3), bx + Inches(3.0), y0 + Inches(0.3), color=STROKE_HI)
    arrow(s, bx + Inches(3.9), y0 + Inches(0.6), bx + Inches(3.9), y0 + Inches(1.35), color=MINT)
    label(s, bx + Inches(4.0), y0 + Inches(0.85), Inches(1.4), "short enough\nor 3 tries", color=MINT,
          size=Pt(10), align=PP_ALIGN.LEFT, h=Inches(0.45))
    elbow_arrow(s, [(bx + Inches(3.3), y0 + Inches(0.6)), (bx + Inches(3.3), y0 + Inches(1.0)),
                    (bx + bw // 2, y0 + Inches(1.0)), (bx + bw // 2, y0 + Inches(0.6))], color=CORAL)
    label(s, bx, y0 + Inches(1.05), Inches(2.4), "too long: try again", color=CORAL, size=Pt(10))
    code_block(s, xs[1], BODY_Y + Inches(2.35), w, Inches(0.6), ["attempt 1: 14 words   attempt 2: 9 words  ✓"],
               size=Pt(11))
    band(s, BODY_Y + Inches(3.3), "Week 10's max_steps as an edge. Safety net: recursion_limit=25 → GraphRecursionError.", accent=CYAN, h=Inches(0.6))
    notes(s, """
LOOPS (12 min). A conditional edge calls a routing function that returns the next node's
name. Point an edge backwards and you have a loop. The live run needed two attempts.
Ask the room: what happens if you forget the attempts check and the model never gets under
12 words? (recursion_limit stops it at 25 steps.)
""")


def s09_react(deck):
    s = deck.slide()
    title(s, "create_agent is two nodes and a back-edge", eyebrow_text="Part 4 · opened up", accent=VIOLET)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.05), w, Inches(3.3), [
        "def agent(state: MessagesState):",
        '    return {"messages":',
        '            [model_with_tools.invoke(state["messages"])]}',
        "",
        "b = StateGraph(MessagesState)",
        'b.add_node("agent", agent)',
        'b.add_node("tools", ToolNode(tools))',
        'b.add_edge(START, "agent")',
        'b.add_conditional_edges("agent", tools_condition)',
        'b.add_edge("tools", "agent")      # the loop',
    ], size=Pt(10.5))
    y0 = BODY_Y + Inches(0.4)
    ax = xs[1] + Inches(0.3)
    diag_box(s, ax, y0, Inches(1.9), Inches(0.7), "agent\n(model)", accent=VIOLET, fill=PANEL_HI, size=Pt(12))
    diag_box(s, ax + Inches(3.3), y0, Inches(1.9), Inches(0.7), "tools\n(ToolNode)", accent=AMBER, size=Pt(12))
    diag_box(s, ax, y0 + Inches(1.6), Inches(1.9), Inches(0.5), "END", accent=TEXT_MUTE, size=Pt(12))
    arrow(s, ax + Inches(1.9), y0 + Inches(0.2), ax + Inches(3.3), y0 + Inches(0.2), color=AMBER)
    label(s, ax + Inches(1.9), y0 - Inches(0.12), Inches(1.4), "tool calls?", color=AMBER, size=Pt(10))
    arrow(s, ax + Inches(3.3), y0 + Inches(0.5), ax + Inches(1.9), y0 + Inches(0.5), color=STROKE_HI)
    label(s, ax + Inches(1.9), y0 + Inches(0.55), Inches(1.4), "results", color=TEXT_MUTE, size=Pt(10))
    arrow(s, ax + Inches(0.95), y0 + Inches(0.7), ax + Inches(0.95), y0 + Inches(1.6), color=MINT)
    label(s, ax + Inches(1.05), y0 + Inches(1.0), Inches(1.6), "no tool calls", color=MINT, size=Pt(10),
          align=PP_ALIGN.LEFT)
    code_block(s, xs[1], BODY_Y + Inches(2.55), w, Inches(0.8), [
        "ai: ['get_price', 'get_price']   # both at once",
        "tool: Orbit: INR 3999   tool: Echo Bar: INR 1799",
    ], size=Pt(10.5))
    band(s, BODY_Y + Inches(3.6), "Now you can change it: a checker after tools, a reviewer before END, "
                                  "a human before tools run.", accent=VIOLET, h=Inches(0.7))
    notes(s, """
REACT BY HAND (15 min). Put this picture next to Week 10's while loop: same thing.
tools_condition is a three-line routing function: tool calls -> "tools", else END.
ToolNode ran both get_price calls from one model turn.
""")


def s10_time_travel(deck):
    s = deck.slide()
    title(s, "Every step is saved. Any step can be rewound.", eyebrow_text="Part 5 · checkpoints",
          accent=AMBER)
    y0 = BODY_Y + Inches(0.25)
    steps = ["Pulse X1?", "tool call", "INR 2499", "answer", "And the Orbit?", "tool call", "answer: Orbit"]
    bw, gap = Inches(1.38), Inches(0.28)
    for i, t in enumerate(steps):
        x = M_L + i * (bw + gap)
        diag_box(s, x, y0, bw, Inches(0.62), t, accent=AMBER if i == 4 else STROKE_HI, size=Pt(11),
                 fill=PANEL_HI if i == 4 else PANEL)
        if i < len(steps) - 1:
            arrow(s, x + bw, y0 + Inches(0.31), x + bw + gap, y0 + Inches(0.31), color=STROKE_HI)
    fx = M_L + 4 * (bw + gap)
    diag_box(s, fx, y0 + Inches(1.35), bw, Inches(0.62), "Echo Bar\ninstead?", accent=MINT, size=Pt(11))
    diag_box(s, fx + 2 * (bw + gap), y0 + Inches(1.35), bw, Inches(0.62), "answer:\nEcho Bar", accent=MINT,
             size=Pt(11))
    arrow(s, fx + bw // 2, y0 + Inches(0.62), fx + bw // 2, y0 + Inches(1.35), color=MINT, dashed=True)
    arrow(s, fx + bw, y0 + Inches(1.66), fx + 2 * (bw + gap), y0 + Inches(1.66), color=MINT)
    label(s, M_L, y0 + Inches(1.5), Inches(5.6), "10 checkpoints for two questions. Pick one, change it, run on:",
          color=TEXT_DIM, size=Pt(12), align=PP_ALIGN.LEFT)
    code_block(s, M_L, y0 + Inches(2.3), CONTENT_W, Inches(1.0), [
        "fork = graph.update_state(snap.config, {\"messages\": [HumanMessage(\"...Echo Bar...\", id=old.id)]})",
        "graph.invoke(None, fork)     # None = continue from here.  Same id = replace, not append.",
    ], size=Pt(11))
    band(s, y0 + Inches(3.55), "Original: \"The Orbit is INR 3999.\"  Branch: \"The Echo Bar is INR 1799.\"  "
                               "Both stay in the history.", accent=AMBER, h=Inches(0.6))
    notes(s, """
TIME TRAVEL (15 min). compile(checkpointer=InMemorySaver()) and a thread_id: that's what gave
memory last week. It also gives history. get_state_history lists every checkpoint newest
first. update_state on an old checkpoint creates a fork; invoke(None, fork) continues from it.

Use cases: debugging (rewind to the step that went wrong, change one thing, rerun what
follows), "regenerate" and "undo" buttons, and what-if testing of routing policy (project).
""")


def s11_stream(deck):
    s = deck.slide()
    title(s, "Three ways to watch it run", eyebrow_text="Part 6 · streaming", accent=AMBER)
    y = table(s, M_L, BODY_Y + Inches(0.05), CONTENT_W,
              ["stream_mode", "You get", "Live output", "Use it for"],
              [["updates", "what each node changed", "['agent'], ['tools'], ['agent']", "progress UIs, logs"],
               ["values", "the whole state after each step", "1, 2, 3, 4 messages", "debugging"],
               ["messages", "LLM tokens as they arrive", "The · price · of · the · Orbit …", "chat typing effect"]],
              col_ratios=[0.7, 1.2, 1.3, 0.9], row_h=Inches(0.6), accent=AMBER, size=Pt(12))
    band(s, y + Inches(0.3), "Filter \"messages\" on metadata[\"langgraph_node\"] to stream only the user-facing node.", accent=AMBER, h=Inches(0.7))
    notes(s, "STREAMING (5 min). Quick. updates is what you'll use most for progress indicators.")


def s12_div_project(deck):
    s = divider(deck, "02", "Project · 45 minutes", "The Nimbus ticket router",
                "Every ticket gets a safety check. No reply goes out without a review.", accent=CORAL)
    notes(s, "TRANSITION. Notebook Part 7.")


def s13_router(deck):
    s = deck.slide()
    title(s, "Read the picture as a policy document", eyebrow_text="Part 7 · the graph", accent=CORAL)
    y0 = BODY_Y + Inches(0.2)
    bw, bh = Inches(1.6), Inches(0.62)
    X = [M_L + i * Inches(2.0) for i in range(6)]
    diag_box(s, X[0], y0 + Inches(1.2), bw, bh, "classify\n(LLM + regex)", accent=VIOLET, fill=PANEL_HI, size=Pt(11))
    diag_box(s, X[1], y0 + Inches(1.2), bw, bh, "assess_urgency", accent=VIOLET, fill=PANEL_HI, size=Pt(11))
    diag_box(s, X[2], y0, bw, bh, "escalate_safety", accent=CORAL, size=Pt(11))
    diag_box(s, X[2], y0 + Inches(1.2), bw, bh, "escalate_human", accent=AMBER, size=Pt(11))
    diag_box(s, X[2], y0 + Inches(2.4), bw, bh, "search_kb", accent=CYAN, size=Pt(11))
    diag_box(s, X[3], y0 + Inches(2.4), bw, bh, "draft_reply", accent=VIOLET, fill=PANEL_HI, size=Pt(11))
    diag_box(s, X[4], y0 + Inches(2.4), bw, bh, "review_reply\n(LLM judge)", accent=VIOLET, fill=PANEL_HI,
             size=Pt(11))
    diag_box(s, X[5], y0 + Inches(2.4), bw, bh, "send_reply", accent=MINT, size=Pt(11))
    mid = bh // 2
    arrow(s, X[0] + bw, y0 + Inches(1.2) + mid, X[1], y0 + Inches(1.2) + mid, color=STROKE_HI)
    arrow(s, X[1] + bw, y0 + Inches(1.2) + Inches(0.1), X[2], y0 + mid, color=CORAL)
    arrow(s, X[1] + bw, y0 + Inches(1.2) + mid, X[2], y0 + Inches(1.2) + mid, color=AMBER)
    arrow(s, X[1] + bw, y0 + Inches(1.2) + bh - Inches(0.1), X[2], y0 + Inches(2.4) + mid, color=CYAN)
    arrow(s, X[2] + bw, y0 + Inches(2.4) + mid, X[3], y0 + Inches(2.4) + mid, color=STROKE_HI)
    arrow(s, X[3] + bw, y0 + Inches(2.4) + mid, X[4], y0 + Inches(2.4) + mid, color=STROKE_HI)
    arrow(s, X[4] + bw, y0 + Inches(2.4) + mid, X[5], y0 + Inches(2.4) + mid, color=MINT)
    elbow_arrow(s, [(X[4] + bw // 2, y0 + Inches(2.4) + bh), (X[4] + bw // 2, y0 + Inches(3.35)),
                    (X[3] + bw // 2, y0 + Inches(3.35)), (X[3] + bw // 2, y0 + Inches(2.4) + bh)], color=CORAL)
    label(s, X[3], y0 + Inches(3.4), bw * 2 + Inches(0.4), "rejected: redraft (max 2)", color=CORAL, size=Pt(10))
    arrow(s, X[4] + bw // 2, y0 + Inches(2.4), X[2] + bw, y0 + Inches(1.2) + bh, color=AMBER, dashed=True)
    label(s, X[3] + Inches(0.3), y0 + Inches(1.75), Inches(1.9), "2 rejections", color=AMBER, size=Pt(10))
    label(s, X[2] + bw + Inches(0.15), y0 + Inches(1.36), Inches(3.4),
          "← urgency ≥ 4, or an account issue", color=AMBER, size=Pt(11), align=PP_ALIGN.LEFT)
    label(s, X[2] + bw + Inches(0.15), y0 + Inches(0.16), Inches(3.4),
          "← regex OR model flagged safety", color=CORAL, size=Pt(11), align=PP_ALIGN.LEFT)
    band(s, y0 + Inches(3.95), "Three places a ticket can end. No path reaches send_reply without review_reply.",
         accent=CORAL, h=Inches(0.6))
    notes(s, """
THE GRAPH (15 min). The safety check is code OR model: a regex on words like burning/smoke,
plus the classifier's flag. Either can fire; neither can be talked out of it.
Urgency is forced to 5 for safety tickets — policy, not a model's opinion.
The review loop is bounded by MAX_DRAFTS = 2, then it escalates to a human.
""")


def s14_results(deck):
    s = deck.slide()
    title(s, "Eight tickets, three kinds of ending", eyebrow_text="Part 7 · live run", accent=CORAL)
    y = table(s, M_L, BODY_Y - Inches(0.05), CONTENT_W,
              ["Ticket", "Intent", "Urgency", "Outcome"],
              [["T-3001  Orbit hot, burning smell", "safety", "5", "ESCALATED to product safety"],
               ["T-3003  charged twice (premium)", "billing", "4", "ESCALATED to a human"],
               ["T-3005  Echo Bar in the pool", "technical", "5", "ESCALATED to a human"],
               ["T-3007  can't log in", "account", "4", "ESCALATED to a human"],
               ["T-3002 · 3004 · 3006 · 3008", "tech · ship · tech · returns", "2–3", "REPLY SENT, first draft approved"]],
              col_ratios=[1.6, 1.1, 0.5, 1.6], row_h=Inches(0.5), accent=CORAL, size=Pt(12))
    code_block(s, M_L, y + Inches(0.15), CONTENT_W, Inches(0.95), [
        "for r in results:   # policy tests: assert on the PATH, not just the answer",
        "    if SAFETY_WORDS.search(text): assert r[\"outcome\"].startswith(\"ESCALATED to product safety\")",
        "    if r[\"outcome\"] == \"REPLY SENT\": assert \"review_reply\" in r[\"path\"]",
    ], size=Pt(10.5))
    band(s, y + Inches(1.3), "policy tests passed. The redraft loop never fired today — exercise 3 makes the "
                             "reviewer stricter.", accent=CORAL, h=Inches(0.6))
    notes(s, """
RESULTS (10 min). Real run. Show the path column in the notebook too: every ticket's journey
through the graph, which you can assert on in a unit test. That's the practical payoff of
drawing the graph: the policy becomes testable.

Be honest about the review loop: in our run every draft was approved the first time.
Results vary run to run. Exercise 3 (reject anything over 60 words) makes the loop fire.
""")


def s15_what_if(deck):
    s = deck.slide()
    title(s, "\"What if they were premium?\"", eyebrow_text="Part 7 · time travel on a real ticket",
          accent=AMBER)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.05), w, Inches(2.6), [
        "after_classify = next(s for s in",
        "    router.get_state_history(cfg)",
        '    if s.next == ("assess_urgency",))',
        "",
        "fork = router.update_state(",
        "    after_classify.config,",
        '    {"customer_tier": "premium",',
        '     "text": text + " third time... NOW."})',
        "router.invoke(None, fork)",
    ], size=Pt(11))
    for i, (head, body, acc) in enumerate([
        ("Original  ·  T-3002", "urgency 3  →  REPLY SENT", MINT),
        ("Rewound, one fact changed", "urgency 4  →  ESCALATED to a human", AMBER),
    ]):
        y = BODY_Y + Inches(0.05) + i * Inches(1.35)
        rect(s, xs[1], y, w, Inches(1.15), fill=PANEL, line=acc)
        label(s, xs[1] + Inches(0.3), y + Inches(0.2), w - Inches(0.6), head.upper(), color=acc,
              size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
        _, tf = textbox(s, xs[1] + Inches(0.3), y + Inches(0.52), w - Inches(0.6), Inches(0.4))
        write(tf, body, size=Pt(16), color=TEXT, bold=True, space_after=0)
    band(s, BODY_Y + Inches(3.0), "Test a routing policy, or debug a bad decision in production, without rerunning everything.", accent=AMBER, h=Inches(0.6))
    notes(s, """
WHAT-IF (8 min). Same ticket, rewound to the checkpoint after classify, one fact changed, and
the graph re-decided from there. The urgency model saw "premium, third time, NOW" and scored 4,
which crosses the escalation threshold.
""")


def s16_takeaways(deck):
    s = deck.slide()
    title(s, "What you take forward", eyebrow_text="Wrap", accent=MINT)
    bullets(s, M_L + Inches(0.2), BODY_Y + Inches(0.2), CONTENT_W - Inches(0.4), [
        "State is a typed dict. Nodes return partial updates. Reducers decide how they merge.",
        "A conditional edge is a router. A back-edge is a loop. Every loop needs a goal and a budget.",
        "create_agent is agent → tools → agent. You can build it now, and change it.",
        "Checkpoints give you memory, history and time travel.",
        "Draw the graph when the order is policy. Let the model choose only where a choice is safe.",
    ], accent=MINT, size=SZ_BODY, step=Inches(0.62))
    band(s, BODY_Y + Inches(3.55), "Next session: a graph that writes code, tests it, fixes its own bugs, and asks you first.", accent=MINT, h=Inches(0.7))
    notes(s, "WRAP (3 min).")


def s17_qna(deck):
    qna(deck, ["01_langgraph_basics.ipynb — rerun it and try the five exercises.",
               "Exercise 3 is the one to do first: make the review loop fire."],
        ["“When is create_agent enough?”", "“Does time travel cost API calls?”",
         "“Where do checkpoints live in production?”"], MINT)
