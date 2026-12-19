"""Week 14 · Session 1: AI agents, and CrewAI fundamentals (single-pass crew)."""

from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

from theme import (AMBER, BG_DEEP, CORAL, CYAN, MINT, PANEL, PANEL_HI, STROKE, STROKE_HI,
                   TEXT, TEXT_DIM, TEXT_MUTE, VIOLET, BODY_Y, CONTENT_W, FONT_MONO, M_L, M_R, W,
                   SZ_BODY, SZ_BODY_SM, SZ_EYEBROW, arrow, badge, card, code_block, cols,
                   diag_box, label, loop_arrow, rect, seq_diagram, subtitle, table, textbox,
                   title, write, notes, _fill, _line)
from common import band, bullets, divider, qna, title_slide
from results import S1

ACC = AMBER          # session 1 accent


def agenda_rows(s, items):
    y = BODY_Y - Inches(0.08)
    for t, name, mins, blurb, accent in items:
        rect(s, M_L, y, CONTENT_W, Inches(0.58), fill=PANEL, line=STROKE)
        b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, M_L, y, Pt(3), Inches(0.58))
        _fill(b, accent); _line(b, None); b.shadow.inherit = False
        label(s, M_L + Inches(0.26), y + Inches(0.17), Inches(0.8), t, color=accent, size=SZ_BODY_SM,
              align=PP_ALIGN.LEFT, bold=True)
        _, tf = textbox(s, M_L + Inches(1.2), y + Inches(0.15), Inches(4.2), Inches(0.32))
        write(tf, name, size=SZ_BODY, color=TEXT, bold=True, space_after=0)
        _, tf = textbox(s, M_L + Inches(5.4), y + Inches(0.17), Inches(1.0), Inches(0.3))
        write(tf, mins, size=SZ_BODY_SM, color=accent, font=FONT_MONO, space_after=0)
        _, tf = textbox(s, M_L + Inches(6.5), y + Inches(0.17), CONTENT_W - Inches(6.7), Inches(0.32))
        write(tf, blurb, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
        y += Inches(0.64)


# ------------------------------------------------------------------ open

def s01_title(deck):
    s = title_slide(deck, "Week 14  ·  Session 1 of 2", "CrewAI",
                    "From one LLM to a team",
                    ["What an AI agent is, then a travel concierge crew built live.",
                     "Session 2 tomorrow: we try to have a conversation with it."], ACC)
    notes(s, """
OPEN (2 min). Frame the two days in one sentence: today we build a team of agents that does
one job very well; tomorrow we try to talk to that team over several messages and watch
where it struggles.

The audience is new to agents. Don't assume they know tool calling or ReAct.
""")


def s02_agenda(deck):
    s = deck.slide()
    title(s, "Three hours", eyebrow_text="Agenda · Session 1", accent=ACC)
    agenda_rows(s, [
        ("0:00", "What is an AI agent?", "35 min", "LLM vs agent: planning, memory, tools", ACC),
        ("0:35", "CrewAI concepts", "30 min", "Agent, Task, Crew, Process, Tools", CYAN),
        ("1:05", "Hands-on 1 · LLM, tools, first agent", "25 min", "Notebook 01 · Parts 1 to 4", MINT),
        ("1:30", "Break", "10 min", "", TEXT_MUTE),
        ("1:40", "Hands-on 2 · the concierge crew", "35 min", "Parts 5 to 7: specialists, context, structured output", MINT),
        ("2:15", "Manager agents, and what's missing", "15 min", "Part 8 to 9: hierarchical process, tomorrow's problem", CORAL),
        ("2:30", "Questions", "30 min", "Doubts, exercises, your use cases", VIOLET),
    ])
    notes(s, """
AGENDA (1 min). 2.5 hours of teaching, 30 minutes of Q&A at the end. Concepts first (65 min),
then everything happens in notebooks/01_crewai_foundations.ipynb.
""")


# ------------------------------------------------------------------ what is an agent

def s03_div_agent(deck):
    s = divider(deck, "01", "Concepts · 35 minutes", "What is an AI agent?",
                "Start from a plain LLM, and add one piece at a time.", accent=ACC)
    notes(s, "TRANSITION. Ask the room: who has used ChatGPT to plan a trip? Keep that in mind.")


def s04_llm_alone(deck):
    s = deck.slide()
    title(s, "A standalone LLM: text in, text out", eyebrow_text="Start here", accent=ACC)
    subtitle(s, "We asked gpt-4.1-mini: \"cheapest flight Bangalore to Goa on 22 Jan 2027, and a hotel under ₹5,000?\"")
    y = BODY_Y + Inches(0.5)
    diag_box(s, M_L, y + Inches(0.5), Inches(2.1), Inches(0.9), "Your question", accent=STROKE_HI)
    arrow(s, M_L + Inches(2.1), y + Inches(0.95), M_L + Inches(2.7), y + Inches(0.95), color=ACC)
    diag_box(s, M_L + Inches(2.7), y + Inches(0.35), Inches(2.0), Inches(1.2), "LLM\n(frozen knowledge)", accent=ACC, fill=PANEL_HI)
    arrow(s, M_L + Inches(4.7), y + Inches(0.95), M_L + Inches(5.3), y + Inches(0.95), color=ACC)
    diag_box(s, M_L + Inches(5.3), y + Inches(0.5), Inches(1.6), Inches(0.9), "Text", accent=STROKE_HI)

    x = M_L + Inches(7.4); w = CONTENT_W - Inches(7.4)
    card(s, x, y - Inches(0.2), w, Inches(1.45), "What it actually said", [
        "\"I don't have real-time access... check MakeMyTrip, Skyscanner\"",
        "then listed 5 Goa hotels it never checked"], accent=CORAL)
    card(s, x, y + Inches(1.35), w, Inches(1.55), "Why", [
        "No live data: knows only what it read in training",
        "No actions: cannot search or book",
        "No memory: forgets you after the reply"], accent=ACC)
    band(s, y + Inches(3.05), "An LLM is a brilliant brain in a jar. It can reason, but it can't look anything up or do anything.",
         accent=ACC)
    notes(s, """
LLM ALONE (5 min). This is notebook Part 1, real output from rehearsal. The model hedged AND
invented: it said it has no real-time data, then confidently listed hotel names. Both failures
have the same cause: the model only has its training data.

Ask: which is worse, the hedge or the invention? (The invention: it looks like an answer.)
""")


def s05_formula(deck):
    s = deck.slide()
    title(s, "Agent = LLM + Planning + Memory + Tools", eyebrow_text="The four parts", accent=ACC)
    cx, cy = W // 2, BODY_Y + Inches(2.15)
    diag_box(s, cx - Inches(1.3), cy - Inches(0.55), Inches(2.6), Inches(1.1), "AGENT", accent=ACC,
             fill=PANEL_HI, size=Pt(20))
    parts = [
        ("LLM · the brain", "Understands the request and decides what to do next.", "Concierge reads: \"Goa, 3 nights, under ₹5,000\"", CYAN,
         M_L, BODY_Y - Inches(0.05)),
        ("Planning · the steps", "Breaks the goal into steps and loops: think, act, observe.", "1. find flight  2. find hotel  3. check visa  4. add up", VIOLET,
         W - M_R - Inches(4.1), BODY_Y - Inches(0.05)),
        ("Memory · the context", "Keeps what matters: this chat, past chats, facts about you.", "\"You said you prefer beach hotels\"", MINT,
         M_L, BODY_Y + Inches(2.75)),
        ("Tools · the hands", "Functions it can call to fetch data or take actions.", "search_flights · search_hotels · check_visa", CORAL,
         W - M_R - Inches(4.1), BODY_Y + Inches(2.75)),
    ]
    for name, what, eg, col, x, y in parts:
        card(s, x, y, Inches(4.1), Inches(1.65), name, [what, ("e.g. " + eg)], accent=col)
        ex = x + Inches(4.1) if x == M_L else x
        ey = y + Inches(0.82)
        tx = cx - Inches(1.3) if x == M_L else cx + Inches(1.3)
        arrow(s, ex, ey, tx, cy, color=col, pt=1.25)
    notes(s, """
THE FORMULA (6 min). The single most important slide of the concept section.
Use the travel desk analogy: the LLM is the agent's judgement, planning is the checklist,
memory is the customer file, tools are the phone and the booking system.

Each of the next four slides zooms into one part.
""")


def s06_planning(deck):
    s = deck.slide()
    title(s, "Planning: the think, act, observe loop", eyebrow_text="Part 2 of 4 · Planning", accent=VIOLET)
    subtitle(s, "Called ReAct (Reason + Act). The agent repeats it until it can give a final answer.")
    y = BODY_Y + Inches(0.75)
    xs = [M_L + Inches(0.5), M_L + Inches(3.3), M_L + Inches(6.1)]
    steps = [("THOUGHT", "\"I need flight prices.\""), ("ACTION", "search_flights(BLR, GOI,\n2027-01-22)"),
             ("OBSERVATION", "QP-1375 · ₹3,890\n6E-512 · ₹4,180 ...")]
    for i, (x, (h, b)) in enumerate(zip(xs, steps)):
        diag_box(s, x, y, Inches(2.4), Inches(1.15), [h, (b, {"bold": False, "color": TEXT_DIM, "size": Pt(11)})],
                 accent=VIOLET, fill=PANEL_HI)
        if i < 2:
            arrow(s, x + Inches(2.4), y + Inches(0.57), xs[i + 1], y + Inches(0.57), color=VIOLET)
    loop_arrow(s, xs[0], y, xs[2] + Inches(2.4) - xs[0], Inches(1.15), "repeat until done", color=VIOLET)
    diag_box(s, M_L + Inches(9.6), y, Inches(2.3), Inches(1.15), ["FINAL ANSWER", ("\"Take QP-1375,\n₹3,890\"", {"bold": False, "color": TEXT_DIM, "size": Pt(11)})],
             accent=MINT, fill=PANEL_HI)
    arrow(s, xs[2] + Inches(2.4), y + Inches(0.57), M_L + Inches(9.6), y + Inches(0.57), color=MINT)
    band(s, y + Inches(2.55), "Planning is what turns \"answer from memory\" into \"find out, then answer\".", accent=VIOLET)
    notes(s, """
PLANNING (5 min). With verbose=True CrewAI prints exactly this: Thought, Action, Action Input,
Observation. In notebook Part 4 they will see it live. Point out that the loop is the LLM
deciding, every step, whether it has enough to answer.
""")


def s07_memory(deck):
    s = deck.slide()
    title(s, "Memory: what the agent keeps", eyebrow_text="Part 3 of 4 · Memory", accent=MINT)
    xs, w = cols(3, gap=Inches(0.3))
    y = BODY_Y + Inches(0.1)
    items = [
        ("Short-term", "This conversation, this task", "\"Same budget as before\" only makes sense if the agent kept turn 1."),
        ("Long-term", "Across sessions and days", "\"Ravi always flies IndiGo and wants aisle seats.\""),
        ("Entity", "Facts about people, places, things", "\"Goa: domestic, no visa. Dubai: e-visa.\""),
    ]
    for x, (h, sub, eg) in zip(xs, items):
        card(s, x, y, w, Inches(2.2), h, [sub, "", "e.g. " + eg], accent=MINT)
    card(s, M_L, y + Inches(2.5), CONTENT_W, Inches(1.05), "The catch", [
        "An LLM call has no memory. Every \"memory\" is text your framework chooses to put back into the prompt. "
        "What goes in, and what gets left out, is a design decision."], accent=CORAL)
    band(s, y + Inches(3.85), "Tomorrow's whole session is about this box.", accent=MINT)
    notes(s, """
MEMORY (5 min). Keep it conceptual today. The key sentence: an LLM call is stateless; memory
is whatever gets put back into the prompt. Tomorrow they will see four different ways of
doing that with CrewAI, and measure each one.
""")


def s08_tools(deck):
    s = deck.slide()
    title(s, "Tools: the model writes the call, your code runs it", eyebrow_text="Part 4 of 4 · Tools", accent=CORAL)
    y = BODY_Y + Inches(0.05)
    code_block(s, M_L, y, Inches(6.4), Inches(3.0), [
        "from crewai.tools import tool",
        "",
        "@tool(\"search_flights\")",
        "def search_flights(origin: str, destination: str,",
        "                   date: str) -> str:",
        "    \"\"\"Search flights between two airports on a date.",
        "    origin/destination are IATA codes, e.g. BLR, GOI.\"\"\"",
        "    hits = [f for f in FLIGHTS if ...]",
        "    return json.dumps(hits)",
    ])
    x = M_L + Inches(6.8); w = CONTENT_W - Inches(6.8)
    card(s, x, y, w, Inches(0.9), "name", ["How the model refers to it"], accent=CORAL)
    card(s, x, y + Inches(1.05), w, Inches(0.9), "docstring", ["Becomes the description: when to use it"], accent=CORAL)
    card(s, x, y + Inches(2.1), w, Inches(0.9), "type hints", ["Become the arguments the model must fill in"], accent=CORAL)
    band(s, y + Inches(3.35), "The LLM never runs code. It asks for a call; CrewAI runs your function and hands back the result.",
         accent=CORAL)
    notes(s, """
TOOLS (5 min). The docstring is a prompt. A vague docstring means the model calls the tool at
the wrong time or with the wrong arguments. That is why the docstring lists the IATA codes.
""")


def s09_llm_vs_agent(deck):
    s = deck.slide()
    title(s, "Same model, same question, two answers", eyebrow_text="LLM vs agent", accent=ACC)
    y = table(s, M_L, BODY_Y - Inches(0.05), CONTENT_W,
              ["", "Standalone LLM", "Agent (same gpt-4.1-mini)"],
              [["How it answers", "From training data", "Plans, calls tools, then answers"],
               ["Flight to Goa", "\"Check MakeMyTrip\"", "QP-1375, Akasa Air, 18:30, ₹3,890"],
               ["Hotel", "5 names it never checked", "Fontainhas Heritage Stay, 4.6★, ₹3,800"],
               ["Live data", "No", "Yes, through tools"],
               ["Remembers you", "No", "If you give it memory"],
               ["Steps", "One shot", "A loop, as many steps as needed"]],
              col_ratios=[0.8, 1.2, 1.6], row_h=Inches(0.5), accent=ACC, size=Pt(13))
    band(s, y + Inches(0.2), "The agent isn't smarter. It has hands (tools) and a process (the loop).", accent=ACC)
    notes(s, """
COMPARISON (3 min). Both rows come from the notebook: Part 1 for the LLM, Part 4 for the agent.
""")


def s10_one_or_many(deck):
    s = deck.slide()
    title(s, "One agent, or a team?", eyebrow_text="Why multi-agent", accent=ACC)
    xs, w = cols(2, gap=Inches(0.4))
    y = BODY_Y
    card(s, xs[0], y, w, Inches(2.5), "One generalist agent", [
        "One long prompt with every rule",
        "Every tool in one list",
        "Hard to see which part went wrong",
        "Fine for small jobs"], accent=TEXT_MUTE)
    card(s, xs[1], y, w, Inches(2.5), "A crew of specialists", [
        "Short, focused prompt per agent",
        "Each agent gets only its own tools",
        "Reusable: the Visa Advisor works in any crew",
        "You can see which specialist got it wrong"], accent=ACC)
    card(s, M_L, y + Inches(2.8), CONTENT_W, Inches(0.95), "The cost", [
        "More agents means more LLM calls and more tokens. Split when focus or reuse is worth it, not by default."],
        accent=CORAL)
    notes(s, """
ONE OR MANY (4 min). This is the bridge into CrewAI. A real travel agency has a flights desk,
a hotels desk and a visa desk, and one person who talks to you. That is exactly our crew.
""")


# ------------------------------------------------------------------ CrewAI

def s11_div_crewai(deck):
    s = divider(deck, "02", "Concepts · 30 minutes", "CrewAI",
                "A framework for teams of agents: who does what, in what order.", accent=CYAN)
    notes(s, "TRANSITION. CrewAI is open source, Python, and built around the idea of a team of role-playing agents.")


def s12_picture(deck):
    s = deck.slide()
    title(s, "CrewAI in one picture", eyebrow_text="The building blocks", accent=CYAN)
    xs, w = cols(5, gap=Inches(0.2))
    y = BODY_Y + Inches(0.05)
    blocks = [("Agent", "a team member", "role, goal, backstory, tools, llm", "Flight Specialist", CYAN),
              ("Task", "a work order", "description, expected_output, agent", "find the cheapest flight", VIOLET),
              ("Tool", "a capability", "a Python function with @tool", "search_flights", CORAL),
              ("Crew", "the team", "agents + tasks + process", "the concierge desk", MINT),
              ("Process", "how work flows", "sequential or hierarchical", "one desk after another", AMBER)]
    for x, (h, what, fields, eg, col) in zip(xs, blocks):
        card(s, x, y, w, Inches(2.75), h, [what, "", fields, "", "e.g. " + eg], accent=col, body_size=Pt(12))
    code_block(s, M_L, y + Inches(2.95), CONTENT_W, Inches(0.9), [
        "crew = Crew(agents=[flight, hotel, visa, concierge], tasks=[t1, t2, t3, t4], process=Process.sequential)",
        "result = crew.kickoff(inputs={\"city\": \"Goa\", \"nights\": 3, ...})      # in Jupyter: await crew.kickoff_async(...)"])
    band(s, y + Inches(4.02), "Tomorrow adds a sixth block: the Flow, for apps with state and steps.", accent=CYAN, h=Inches(0.6))
    notes(s, """
BUILDING BLOCKS (6 min). Five nouns. If they remember these, they can read any CrewAI code.
Mention Flows exist; they are the subject of tomorrow's last hour.
""")


def s13_agent(deck):
    s = deck.slide()
    title(s, "Agent: describe a person you'd hire", eyebrow_text="Agent", accent=CYAN)
    y = BODY_Y + Inches(0.05)
    code_block(s, M_L, y, Inches(6.6), Inches(3.2), [
        "flight_agent = Agent(",
        "    role=\"Flight Specialist\",",
        "    goal=\"Find the best-value flight for the",
        "          traveller's route and date\",",
        "    backstory=\"Ten years booking flights out of India.",
        "               You never quote a flight you have",
        "               not looked up.\",",
        "    tools=[search_flights],",
        "    llm=LLM(model=\"gpt-4.1-mini\", temperature=0.2),",
        ")",
    ])
    x = M_L + Inches(7.0); w = CONTENT_W - Inches(7.0)
    for i, (h, b, col) in enumerate([("role", "Who it is. Shown to other agents too.", CYAN),
                                      ("goal", "What success looks like.", VIOLET),
                                      ("backstory", "Judgement and tone. Put rules here.", AMBER),
                                      ("tools / llm", "What it can use, which brain runs it.", CORAL)]):
        card(s, x, y + i * Inches(0.8), w, Inches(0.7), h, [b], accent=col, pad=Inches(0.16))
    band(s, y + Inches(3.5), "All three text fields become the agent's system prompt. They are instructions, not enforcement.",
         accent=CYAN)
    notes(s, """
AGENT (5 min). Exercise 3 in the notebook makes the point: change the backstory to "budgets
are flexible" and watch it break the budget. Prompts steer; code enforces.
""")


def s14_task(deck):
    s = deck.slide()
    title(s, "Task: the work order", eyebrow_text="Task", accent=VIOLET)
    y = BODY_Y + Inches(0.05)
    code_block(s, M_L, y, Inches(7.0), Inches(3.2), [
        "t_flight = Task(",
        "    description=\"Find the cheapest flight from {origin}",
        "                 to {destination} on {date}.\",",
        "    expected_output=\"One flight: id, airline, price in INR.\",",
        "    agent=flight_agent)",
        "",
        "t_plan = Task(",
        "    description=\"Write the trip plan for {city}, {nights} nights.\",",
        "    agent=concierge,",
        "    context=[t_flight, t_hotel, t_visa])   # reads their outputs",
    ])
    x = M_L + Inches(7.4); w = CONTENT_W - Inches(7.4)
    card(s, x, y, w, Inches(1.0), "{placeholders}", ["Filled from kickoff(inputs=...)."], accent=VIOLET)
    card(s, x, y + Inches(1.1), w, Inches(1.0), "expected_output", ["Defines \"done\". Vague here, vague answer."], accent=AMBER)
    card(s, x, y + Inches(2.2), w, Inches(1.0), "context", ["How one agent's work reaches another."], accent=MINT)
    band(s, y + Inches(3.5), "Agents are who. Tasks are what. Most quality problems are fixed in the task, not the agent.",
         accent=VIOLET)
    notes(s, """
TASK (5 min). Spend time on context=[...]: without it, the concierge never sees the specialists'
results. Also show output_pydantic is a Task field (notebook Part 7).
""")


def s15_process(deck):
    s = deck.slide()
    title(s, "Process: who decides the order?", eyebrow_text="Crew and Process", accent=MINT)
    xs, w = cols(2, gap=Inches(0.5))
    y = BODY_Y + Inches(0.05)
    for x, h, col in [(xs[0], "Process.sequential", MINT), (xs[1], "Process.hierarchical", AMBER)]:
        label(s, x, y, w, h, color=col, size=Pt(14), bold=True)
    bw = Inches(1.35); by = y + Inches(0.7)
    names = ["Flight", "Hotel", "Visa", "Concierge"]
    for i, n in enumerate(names):
        bx = xs[0] + i * (bw + Inches(0.12))
        diag_box(s, bx, by, bw, Inches(0.7), n, accent=MINT, size=Pt(12))
        if i < 3:
            arrow(s, bx + bw, by + Inches(0.35), bx + bw + Inches(0.12), by + Inches(0.35), color=MINT)
    mx = xs[1] + w // 2 - Inches(1.0)
    diag_box(s, mx, by - Inches(0.1), Inches(2.0), Inches(0.7), "Manager (LLM)", accent=AMBER, fill=PANEL_HI, size=Pt(12))
    for i, n in enumerate(names[:3]):
        bx = xs[1] + Inches(0.2) + i * Inches(1.95)
        diag_box(s, bx, by + Inches(1.3), Inches(1.6), Inches(0.6), n, accent=AMBER, size=Pt(12))
        arrow(s, mx + Inches(1.0), by + Inches(0.6), bx + Inches(0.8), by + Inches(1.3), color=AMBER, pt=1.1)
    card(s, xs[0], by + Inches(2.25), w, Inches(1.3), "You decide", ["Predictable, cheaper, easy to debug.", "Use when the steps are known."], accent=MINT)
    card(s, xs[1], by + Inches(2.25), w, Inches(1.3), "An LLM decides", [
        f"Flexible, but in our run: {S1['hier_ratio']} the tokens of sequential.", "Use when steps depend on findings."], accent=AMBER)
    notes(s, f"""
PROCESS (5 min). Measured in rehearsal (notebook Part 8): sequential {S1['seq_tokens']} tokens,
hierarchical {S1['hier_tokens']} tokens for the same Goa plan. A travel desk has known steps,
so sequential is the right default.
""")


def s16_our_crew(deck):
    s = deck.slide()
    title(s, "Our project: the travel concierge crew", eyebrow_text="What we build today", accent=CYAN)
    y = BODY_Y + Inches(0.3)
    diag_box(s, M_L, y + Inches(1.0), Inches(2.3), Inches(1.6),
             ["inputs", ("origin · city · date\nnights · budget\npassport", {"bold": False, "color": TEXT_DIM, "size": Pt(11)})],
             accent=STROKE_HI)
    specs = [("Flight Specialist", "search_flights", CYAN), ("Hotel Specialist", "search_hotels", VIOLET),
             ("Visa Advisor", "check_visa", CORAL)]
    sx = M_L + Inches(3.0)
    for i, (n, t, col) in enumerate(specs):
        yy = y + i * Inches(1.25)
        diag_box(s, sx, yy, Inches(2.8), Inches(0.95), [n, (t, {"bold": False, "color": col, "size": Pt(11), "font": FONT_MONO})],
                 accent=col)
        arrow(s, M_L + Inches(2.3), y + Inches(1.8), sx, yy + Inches(0.47), color=STROKE_HI, pt=1)
        arrow(s, sx + Inches(2.8), yy + Inches(0.47), sx + Inches(3.6), y + Inches(1.8), color=col, pt=1.1)
    diag_box(s, sx + Inches(3.6), y + Inches(1.0), Inches(2.6), Inches(1.6),
             ["Lead Concierge", ("context = all three\nno tools", {"bold": False, "color": TEXT_DIM, "size": Pt(11)})],
             accent=AMBER, fill=PANEL_HI)
    arrow(s, sx + Inches(6.2), y + Inches(1.8), sx + Inches(6.8), y + Inches(1.8), color=AMBER)
    diag_box(s, sx + Inches(6.8), y + Inches(1.2), Inches(1.75), Inches(1.2), "Trip plan\n₹15,290", accent=MINT)
    band(s, y + Inches(3.9), "Single-pass: one request in, one plan out. Run it again with Dubai: same crew, new inputs.",
         accent=CYAN, h=Inches(0.6))
    notes(s, """
OUR CREW (4 min). Four agents, three tools, sequential. Same travel data as the Agents SDK week
if anyone has seen it: flights, hotels and visa rules are small Python lists, so results are
reproducible. Expected Goa answer: QP-1375 ₹3,890 + Fontainhas ₹3,800 x 3 = ₹15,290.
""")


def s17_gotcha(deck):
    s = deck.slide()
    title(s, "Two things that bite in a notebook", eyebrow_text="Before you run", accent=CORAL)
    xs, w = cols(2, gap=Inches(0.4))
    y = BODY_Y
    card(s, xs[0], y, w, Inches(1.5), "kickoff() fails inside Jupyter", [
        "\"Agent execution was invoked synchronously from within a running event loop\"",
        "Use: result = await crew.kickoff_async(inputs=...)"], accent=CORAL)
    code_block(s, xs[0], y + Inches(1.7), w, Inches(1.5), [
        "# script (.py)", "result = crew.kickoff(inputs=trip)", "# notebook", "result = await crew.kickoff_async(inputs=trip)"])
    card(s, xs[1], y, w, Inches(1.5), "Sharing one LLM object inflates token counts", [
        "CrewAI sums usage per agent's LLM object. Four agents sharing one LLM = counted four times.",
        "Use: a fresh LLM(...) per agent"], accent=AMBER)
    code_block(s, xs[1], y + Inches(1.7), w, Inches(1.5), [
        "def new_llm():", "    return LLM(model=\"gpt-4.1-mini\")", "", "Agent(..., llm=new_llm())"])
    band(s, y + Inches(3.5), "Both found while building today's notebook with crewai 1.15.54. Pin your version.", accent=CORAL)
    notes(s, """
GOTCHAS (3 min). Say these before hands-on, or half the room hits the first one in Part 4.
The first token count in rehearsal was 4x too high because of the shared LLM object.
""")


# ------------------------------------------------------------------ hands-on

def s18_div_hands_on(deck):
    s = divider(deck, "03", "Hands-on · 85 minutes", "Build the concierge crew",
                "notebooks/01_crewai_foundations.ipynb", accent=MINT)
    notes(s, "TRANSITION. Everyone opens notebook 01 and runs the setup cell. Check keys work before Part 1.")


def s19_notebook_map(deck):
    s = deck.slide()
    title(s, "The notebook, part by part", eyebrow_text="Notebook 01", accent=MINT)
    y = table(s, M_L, BODY_Y - Inches(0.1), CONTENT_W, ["Part", "You build", "Concept"],
              [["1", "Ask a plain LLM the travel question", "LLM alone: hedges and invents"],
               ["2 to 3", "Travel data and three @tool functions", "Tools: docstring = description"],
               ["4", "One agent, one task, one crew", "role/goal/backstory, the ReAct loop, {inputs}"],
               ["5", "Four specialists, context=[...]", "Multi-agent, sequential process"],
               ["6", "Same crew, Dubai", "A crew is a reusable function"],
               ["7", "TripPlan with output_pydantic", "Structured output; code does the maths"],
               ["8", "A manager agent", "Hierarchical process, and its cost"],
               ["9", "A follow-up question", "Tomorrow's problem: no state"]],
              col_ratios=[0.45, 1.6, 1.6], row_h=Inches(0.47), accent=MINT, size=Pt(12))
    notes(s, "MAP (1 min). Keep this on screen during hands-on so people know where they are.")


def s20_findings(deck):
    s = deck.slide()
    title(s, "What happened when we ran it", eyebrow_text="Rehearsal findings", accent=ACC)
    y = table(s, M_L, BODY_Y - Inches(0.1), CONTENT_W, ["Where", "What we saw", "Lesson"],
              [["Part 1", "Plain LLM said it has no live data, then listed 5 unchecked hotels", "Hedging and inventing have one cause"],
               ["Part 5", S1["visa_skip"], "A tool is an option, not a guarantee"],
               ["Part 7", S1["sum_error"], "The LLM chooses, the code counts"],
               ["Part 8", f"Hierarchical used {S1['hier_ratio']} the tokens of sequential", "Flexibility costs tokens"],
               ["Part 9", "The follow-up \"cheaper than before\" got a request for all details", "A crew run has no past"]],
              col_ratios=[0.55, 2.1, 1.3], row_h=Inches(0.62), accent=ACC, size=Pt(12))
    band(s, y + Inches(0.2), "Your runs will differ a little. Look for these patterns, not the exact words.", accent=ACC, h=Inches(0.6))
    notes(s, """
FINDINGS (5 min). All real, from the saved notebook outputs. If someone's run differs, that is
the point: LLM agents are not deterministic, which is why checks belong in code.
""")


def s21_recap(deck):
    s = deck.slide()
    title(s, "Recap", eyebrow_text="Session 1", accent=ACC)
    y = bullets(s, M_L, BODY_Y, CONTENT_W, [
        "An agent is an LLM that can plan, remember and use tools, in a loop.",
        "CrewAI: Agents (who) do Tasks (what) with Tools, organised as a Crew with a Process.",
        "context=[...] passes work between agents. {placeholders} make the crew reusable.",
        "Sequential when you know the steps. Hierarchical costs more for flexibility.",
        "Prompts steer, code enforces: structured output, totals computed in Python.",
    ], accent=ACC, step=Inches(0.58))
    card(s, M_L, y + Inches(0.25), CONTENT_W, Inches(1.2), "Tomorrow", [
        "The traveller replies: \"Looks good, but can you find a hotel on the beach?\"",
        "Our crew has already finished. It doesn't know there was a previous answer. We fix that four ways, and measure each."],
        accent=CORAL)
    notes(s, "RECAP (3 min). Read the tomorrow card out loud. It sets up Session 2.")


def s22_qna(deck):
    s = qna(deck, ["30 minutes. Bring your errors, your exercises, and your own use cases."],
            ["When would you NOT use multiple agents?", "Why did the Visa Advisor skip its tool?",
             "Which part of your job is a crew?"], ACC)
    notes(s, "Q&A (30 min). Seed questions on screen if the room is quiet.")
