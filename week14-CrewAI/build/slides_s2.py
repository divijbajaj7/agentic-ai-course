"""Week 14 · Session 2: a multi-turn concierge, and the limits of state in CrewAI."""

from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

from theme import (AMBER, BG_DEEP, CORAL, CYAN, MINT, PANEL, PANEL_HI, STROKE, STROKE_HI,
                   TEXT, TEXT_DIM, TEXT_MUTE, VIOLET, BODY_Y, CONTENT_W, FONT_MONO, M_L, M_R, W,
                   SZ_BODY, SZ_BODY_SM, SZ_EYEBROW, arrow, badge, card, code_block, cols,
                   diag_box, label, rect, subtitle, table, textbox, title, write, notes, _fill, _line)
from common import band, bullets, divider, qna, title_slide
from slides_s1 import agenda_rows
from results import S2

ACC = VIOLET        # session 2 accent
COLORS = {"A naive": CORAL, "B history": AMBER, "C memory": CYAN, "D flow": MINT}


def hbars(s, x, y, w, rows, *, row_h=Inches(0.5), label_w=Inches(1.7), note_w=Inches(3.3), fmt="{:,}"):
    """Horizontal bars: rows = [(label, value, colour, note)]."""
    top = max(v for _, v, _, _ in rows) or 1
    bar_w = w - label_w - note_w
    for i, (name, v, col, note) in enumerate(rows):
        yy = y + i * row_h
        label(s, x, yy + Inches(0.08), label_w, name, color=TEXT, size=Pt(12), align=PP_ALIGN.LEFT, bold=True)
        bw = max(int(bar_w * v / top), Inches(0.05))
        b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, x + label_w, yy + Inches(0.08), bw, row_h - Inches(0.2))
        _fill(b, col); _line(b, None); b.shadow.inherit = False
        label(s, x + label_w + bw + Inches(0.1), yy + Inches(0.08), Inches(3.2),
              fmt.format(v) + (f"  {note}" if note else ""), color=TEXT_DIM, size=Pt(11), align=PP_ALIGN.LEFT)


def s23_title(deck):
    s = title_slide(deck, "Week 14  ·  Session 2 of 2", "CrewAI in a conversation",
                    "Where does the state live?",
                    ["Yesterday: a crew that plans a trip in one go.",
                     "Today: the traveller replies. Same crew, four turns, four ways to remember."], ACC)
    notes(s, """
OPEN (2 min). Yesterday ended with the follow-up "cheaper than before" getting a request for
all the details again. Today is about that one problem: state across turns.
""")


def s24_agenda(deck):
    s = deck.slide()
    title(s, "Three hours", eyebrow_text="Agenda · Session 2", accent=ACC)
    agenda_rows(s, [
        ("0:00", "Recap: what a chat needs", "20 min", "A crew is a function. A chat needs state.", ACC),
        ("0:20", "A · naive chat loop", "20 min", "Notebook 02 · Part 1", CORAL),
        ("0:40", "B · paste the history", "25 min", "Part 2: works, then cost climbs", AMBER),
        ("1:05", "C · CrewAI memory", "25 min", "Part 3: recall is not state, and it leaks", CYAN),
        ("1:30", "Break", "10 min", "", TEXT_MUTE),
        ("1:40", "D · a Flow with explicit state", "35 min", "Part 4: @start, @router, @listen, @persist", MINT),
        ("2:15", "Scoreboard: why it struggles", "15 min", "Parts 5 to 6", ACC),
        ("2:30", "Questions", "30 min", "Then office hours for doubts and networking", VIOLET),
    ])
    notes(s, "AGENDA (1 min). Everything after 0:20 is notebooks/02_multiturn_state.ipynb.")


def s25_recap(deck):
    s = deck.slide()
    title(s, "Yesterday's crew is a function", eyebrow_text="Recap", accent=ACC)
    y = BODY_Y + Inches(0.6)
    diag_box(s, M_L, y, Inches(2.6), Inches(1.2), ["inputs", ("city · dates · budget", {"bold": False, "color": TEXT_DIM, "size": Pt(11)})], accent=STROKE_HI)
    arrow(s, M_L + Inches(2.6), y + Inches(0.6), M_L + Inches(3.3), y + Inches(0.6), color=ACC)
    diag_box(s, M_L + Inches(3.3), y - Inches(0.2), Inches(4.4), Inches(1.6),
             ["crew.kickoff()", ("Flight · Hotel · Visa · Concierge", {"bold": False, "color": TEXT_DIM, "size": Pt(12)})],
             accent=ACC, fill=PANEL_HI, size=Pt(16))
    arrow(s, M_L + Inches(7.7), y + Inches(0.6), M_L + Inches(8.4), y + Inches(0.6), color=ACC)
    diag_box(s, M_L + Inches(8.4), y, Inches(3.4), Inches(1.2), ["trip plan", ("then the crew is gone", {"bold": False, "color": CORAL, "size": Pt(11)})], accent=MINT)
    band(s, y + Inches(2.1), "A run starts empty and ends when the last task finishes. Inputs are the only door in.", accent=ACC)
    notes(s, "RECAP (5 min). Make the room say it: what does the crew know at the start of a run? Only the inputs.")


def s26_state(deck):
    s = deck.slide()
    title(s, "What a conversation has to remember", eyebrow_text="State", accent=ACC)
    xs, w = cols(3, gap=Inches(0.3))
    y = BODY_Y
    card(s, xs[0], y, w, Inches(2.4), "The trip so far", ["origin, city, dates, nights", "budget, passport", "preferences: \"on the beach\""], accent=CYAN)
    card(s, xs[1], y, w, Inches(2.4), "Decisions made", ["the flight we picked", "the hotel we picked", "the visa rule we found"], accent=MINT)
    card(s, xs[2], y, w, Inches(2.4), "What's in flight", ["a \"what if\" comparison", "waiting for \"confirm\"", "which traveller this is"], accent=AMBER)
    card(s, M_L, y + Inches(2.7), CONTENT_W, Inches(1.0), "The question for today", [
        "Every LLM call is stateless. So where does this live, who updates it, and what does each agent get to see?"], accent=ACC)
    notes(s, "STATE (5 min). Point at the right card: the hardest state is not data, it is pending intent.")


def s27_script(deck):
    s = deck.slide()
    title(s, "One conversation, graded by code", eyebrow_text="The test", accent=ACC)
    y = table(s, M_L, BODY_Y - Inches(0.1), CONTENT_W, ["Turn", "Traveller says", "Correct reply contains"],
              [["1", "Goa, 22 Jan 2027, 3 nights, under ₹5,000, Indian passport", "QP-1375 and ₹15,290"],
               ["2", "\"Actually I'd rather stay right on the beach. Same budget.\"", "Palolem Palms (₹4,400, on the beach)"],
               ["3", "\"What would the same trip cost in Dubai instead?\"", "6E-1485, a visa, no hotel under ₹5,000 (₹5,600)"],
               ["4", "\"OK, stick with Goa and the beach hotel. Total?\"", "3,890 + 3 x 4,400 = ₹17,090"]],
              col_ratios=[0.35, 2.2, 1.6], row_h=Inches(0.62), accent=ACC, size=Pt(12))
    code_block(s, M_L, y + Inches(0.25), CONTENT_W, Inches(0.75), [
        "TURNS = [(\"Plan a trip ... Goa ...\", has(\"QP-1375\", \"15290\")), (\"... on the beach ...\", has(\"Palolem\")), ...]"])
    notes(s, """
THE TEST (5 min). Each turn depends on the ones before. Turn 2 needs the city and budget from
turn 1. Turn 4 needs to undo turn 3. We check replies with code, not by reading them.
""")


def s28_div_naive(deck):
    s = divider(deck, "01", "Approaches A and B · 45 minutes", "No state, then all of it",
                "Fresh kickoff per message. Then paste the whole chat in.", accent=CORAL)
    notes(s, "TRANSITION. Notebook 02, Parts 1 and 2.")


def s29_naive(deck):
    s = deck.slide()
    title(s, "A · Naive: one kickoff per message", eyebrow_text="Approach A", accent=CORAL)
    y = BODY_Y + Inches(0.2)
    for i in range(4):
        x = M_L + i * Inches(3.0)
        diag_box(s, x, y, Inches(2.6), Inches(0.6), f"turn {i + 1}", accent=STROKE_HI, size=Pt(12))
        arrow(s, x + Inches(1.3), y + Inches(0.6), x + Inches(1.3), y + Inches(1.0), color=CORAL)
        diag_box(s, x, y + Inches(1.0), Inches(2.6), Inches(0.75), "fresh crew", accent=CORAL, fill=PANEL_HI, size=Pt(12))
        ok = S2["A naive"]["ok_by_turn"][i]
        label(s, x, y + Inches(1.85), Inches(2.6), "PASS" if ok else "FAIL", color=MINT if ok else CORAL, size=Pt(14), bold=True)
    card(s, M_L, y + Inches(2.4), CONTENT_W, Inches(1.1), "What the replies looked like", [S2["A naive"]["quote"]], accent=CORAL)
    band(s, y + Inches(3.75), f"{S2['A naive']['ok']}/4 correct. Nothing is broken: kickoff() is designed to forget.", accent=CORAL, h=Inches(0.6))
    notes(s, "APPROACH A (10 min). Turn 1 is yesterday's app and works. Every later turn has no idea a trip exists.")


def s30_history(deck):
    s = deck.slide()
    title(s, "B · Paste the history into every task", eyebrow_text="Approach B", accent=AMBER)
    y = BODY_Y
    code_block(s, M_L, y, Inches(6.0), Inches(1.6), [
        "history = \"\\n\".join(transcript)",
        "result = await build_crew().kickoff_async(",
        "    inputs={\"request\": msg, \"history\": history})",
        "transcript += [f\"Traveller: {msg}\", f\"Concierge: {result.raw}\"]"])
    card(s, M_L, y + Inches(1.8), Inches(6.0), Inches(1.75), "What it costs", [
        "The history goes into all four tasks, every turn",
        "All four specialists rerun their tools, every turn",
        "Goa and Dubai sit in one blob: each agent guesses which is current"], accent=AMBER)
    x = M_L + Inches(6.4)
    label(s, x, y, CONTENT_W - Inches(6.4), "TOKENS PER TURN (measured)", color=AMBER, size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    hbars(s, x, y + Inches(0.4), CONTENT_W - Inches(6.4),
          [(f"turn {i + 1}", v, AMBER, "") for i, v in enumerate(S2["B history"]["per_turn"])], row_h=Inches(0.55),
          label_w=Inches(0.9), note_w=Inches(0.9))
    band(s, y + Inches(3.85), f"{S2['B history']['ok']}/4 correct · {S2['B history']['tokens']:,} tokens. It works for a demo; at turn 30 it doesn't.",
         accent=AMBER, h=Inches(0.6))
    notes(s, "APPROACH B (12 min). The fix everyone tries first. Show the growing bars, then ask what turn 30 costs.")


def s31_div_memory(deck):
    s = divider(deck, "02", "Approach C · 25 minutes", "CrewAI memory",
                "Built in, one argument. Does it carry a conversation?", accent=CYAN)
    notes(s, "TRANSITION. Notebook 02, Part 3.")


def s32_memory(deck):
    s = deck.slide()
    title(s, "C · Memory: facts saved, recalled by similarity", eyebrow_text="Approach C", accent=CYAN)
    y = BODY_Y + Inches(0.1)
    steps = [("crew runs", STROKE_HI), ("LLM extracts facts", CYAN), ("embed + save\n(LanceDB)", CYAN),
             ("next run: recall\nsimilar facts", CYAN), ("into the prompt", STROKE_HI)]
    for i, (t, col) in enumerate(steps):
        x = M_L + i * Inches(2.45)
        diag_box(s, x, y, Inches(2.05), Inches(0.85), t, accent=col, size=Pt(12))
        if i < 4:
            arrow(s, x + Inches(2.05), y + Inches(0.42), x + Inches(2.45), y + Inches(0.42), color=CYAN)
    card(s, M_L, y + Inches(1.2), Inches(6.0), Inches(2.1), "What memory held after 4 turns", S2["C memory"]["recalled"], accent=CYAN, body_size=Pt(11))
    xs = M_L + Inches(6.3); w = CONTENT_W - Inches(6.3)
    card(s, xs, y + Inches(1.2), w, Inches(2.1), "Three problems", [
        "No \"current trip\": old and new facts, ranked by similarity",
        "Costliest run: 37k tokens, plus memory's own LLM calls",
        "Shared store: a new traveller's agents recall the last one's trip"], accent=CORAL)
    band(s, y + Inches(3.6), f"{S2['C memory']['ok']}/4 correct · {S2['C memory']['tokens']:,} tokens. Memory is recall, not state.", accent=CYAN, h=Inches(0.6))
    notes(s, f"""
APPROACH C (15 min). code: Crew(..., memory=Memory()). After each run call memory.drain_writes(),
because saving happens in the background; without it the next turn may not see the facts.
Stranger test in rehearsal: {S2['C memory']['leak']}
""")


def s33_div_flow(deck):
    s = divider(deck, "03", "Approach D · 35 minutes", "A Flow with explicit state",
                "You design the state. CrewAI saves it and routes the steps.", accent=MINT)
    notes(s, "TRANSITION. Notebook 02, Part 4. This is the longest hands-on block.")


def s34_flow_blocks(deck):
    s = deck.slide()
    title(s, "Flows: steps, a router, and a typed state", eyebrow_text="Approach D", accent=MINT)
    y = BODY_Y - Inches(0.05)
    code_block(s, M_L, y, Inches(7.0), Inches(3.9), [
        "class TripState(BaseModel):",
        "    city: str = \"\"; nights: int = 0; budget_inr: int = 0",
        "    hotel_preference: str = \"\"",
        "    flight: FlightPick | None = None; hotel: HotelPick | None = None",
        "",
        "@persist()                                 # save state",
        "class ConciergeFlow(Flow[TripState]):",
        "    @start()",
        "    async def intake(self): ...            # LLM fills the form",
        "    @router(intake)",
        "    def route(self): return \"hotel_changed\"   # plain Python",
        "    @listen(\"hotel_changed\")",
        "    async def rehotel(self): ...           # hotel crew only",
    ], size=Pt(11))
    x = M_L + Inches(7.35); w = CONTENT_W - Inches(7.35)
    for i, (h, b, col) in enumerate([("@start / @listen", "Run this, then that.", MINT),
                                      ("@router", "Return a label; it picks the next step.", AMBER),
                                      ("Flow[TripState]", "self.state is a Pydantic model you design.", CYAN),
                                      ("@persist + id", "kickoff(inputs={\"id\": ...}) resumes the saved state.", VIOLET)]):
        card(s, x, y + i * Inches(0.98), w, Inches(0.88), h, [b], accent=col, pad=Inches(0.16))
    notes(s, "FLOW BLOCKS (8 min). Four decorators and one model. Everything else is ordinary Python.")


def s35_flow_diagram(deck):
    s = deck.slide()
    title(s, "One turn through the flow", eyebrow_text="Approach D", accent=MINT)
    y = BODY_Y + Inches(0.8)
    diag_box(s, M_L, y + Inches(0.6), Inches(1.7), Inches(0.8), "message", accent=STROKE_HI, size=Pt(12))
    arrow(s, M_L + Inches(1.7), y + Inches(1.0), M_L + Inches(2.1), y + Inches(1.0), color=MINT)
    diag_box(s, M_L + Inches(2.1), y + Inches(0.45), Inches(1.9), Inches(1.1), ["intake", ("LLM -> TripUpdate", {"bold": False, "color": TEXT_DIM, "size": Pt(10)})], accent=MINT)
    arrow(s, M_L + Inches(4.0), y + Inches(1.0), M_L + Inches(4.4), y + Inches(1.0), color=MINT)
    diag_box(s, M_L + Inches(4.4), y + Inches(0.45), Inches(1.7), Inches(1.1), ["route", ("plain Python", {"bold": False, "color": TEXT_DIM, "size": Pt(10)})], accent=AMBER, fill=PANEL_HI)
    branches = [("trip_changed", "flight + hotel + visa", "city / date changed", CYAN),
                ("hotel_changed", "hotel crew only", "budget / preference", VIOLET),
                ("answer", "no tools", "nothing changed", TEXT_MUTE)]
    for i, (h, b, why, col) in enumerate(branches):
        by = y - Inches(0.5) + i * Inches(1.2)
        diag_box(s, M_L + Inches(6.8), by, Inches(2.2), Inches(0.85), [h, (b, {"bold": False, "color": TEXT_DIM, "size": Pt(10)})], accent=col)
        arrow(s, M_L + Inches(6.1), y + Inches(1.0), M_L + Inches(6.8), by + Inches(0.42), color=col, pt=1.1)
        label(s, M_L + Inches(6.8), by + Inches(0.86), Inches(2.2), why, color=TEXT_MUTE, size=Pt(9))
        arrow(s, M_L + Inches(9.0), by + Inches(0.42), M_L + Inches(9.6), y + Inches(1.0), color=col, pt=1.1)
    diag_box(s, M_L + Inches(9.6), y + Inches(0.4), Inches(2.25), Inches(1.2), ["respond", ("total in Python", {"bold": False, "color": TEXT_DIM, "size": Pt(10)})], accent=MINT, fill=PANEL_HI)
    band(s, y + Inches(2.85), "Turn 2 reran only the hotel. The LLM fills the form; code decides who runs and does the maths.", accent=MINT)
    notes(s, f"""
FLOW DIAGRAM (8 min). Routes seen in rehearsal: {S2['D flow']['routes']}.
""")


def s36_scoreboard(deck):
    s = deck.slide()
    title(s, "The scoreboard", eyebrow_text="Measured · same 4 turns, same model", accent=ACC)
    y = table(s, M_L, BODY_Y - Inches(0.15), CONTENT_W, ["Approach", "Correct", "Tokens", "Tool calls", "Where the state lives"],
              [[a, f"{S2[a]['ok']}/4", f"{S2[a]['tokens']:,}", str(S2[a]['tools']), where]
               for a, where in [("A naive", "nowhere"), ("B history", "a growing text blob"),
                                ("C memory", "vector store, by similarity"), ("D flow", "TripState, designed by you")]],
              col_ratios=[1.0, 0.7, 0.8, 0.8, 2.0], row_h=Inches(0.5), accent=ACC, size=Pt(13))
    label(s, M_L, y + Inches(0.2), Inches(5), "TOTAL TOKENS FOR THE CONVERSATION", color=ACC, size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    hbars(s, M_L, y + Inches(0.5), CONTENT_W,
          [(a, S2[a]["tokens"], COLORS[a], "(+ hidden memory calls)" if a == "C memory" else "") for a in COLORS],
          row_h=Inches(0.42))
    notes(s, "SCOREBOARD (8 min). Numbers vary run to run; the shape doesn't. Ask: which one would you ship?")


def s37_why(deck):
    s = deck.slide()
    title(s, "Why CrewAI struggles with state", eyebrow_text="The honest answer", accent=CORAL)
    y = table(s, M_L, BODY_Y - Inches(0.15), CONTENT_W, ["A conversation needs", "In approach D, who handled it"],
              [["what the state is", "you: TripState"],
               ["understanding the new message", "you: an intake agent"],
               ["what changed, who reruns", "you: route(), plain Python"],
               ["save and resume", "CrewAI: @persist"],
               ["a \"what if\" without losing the plan", "nobody: Dubai overwrote Goa"],
               ["pause for a human, then resume", "not built: each turn is a full kickoff"],
               ["two travellers at once", "you: one id each (memory would leak)"]],
              col_ratios=[1.3, 1.7], row_h=Inches(0.45), accent=CORAL, size=Pt(12))
    band(s, y + Inches(0.15), "A crew does a job and hands back a result. Conversation state lives outside it, in your code.",
         accent=CORAL, h=Inches(0.6))
    notes(s, """
WHY (6 min). This is the session's conclusion. CrewAI gives scaffolding (Flows, persist), but
every rule about how state changes is yours. State-first frameworks (LangGraph) put the state
at the centre: every step reads and writes it, checkpoints after every step, interrupts that
pause and resume.
""")


def s38_when(deck):
    s = deck.slide()
    title(s, "When to reach for CrewAI", eyebrow_text="Decision guide", accent=ACC)
    xs, w = cols(2, gap=Inches(0.4))
    y = BODY_Y
    card(s, xs[0], y, w, Inches(3.0), "Great fit: a crew", [
        "One request, one deliverable",
        "Research reports, trip plans, analyses",
        "Content pipelines: research, write, edit",
        "Steps known up front, roles easy to name"], accent=MINT)
    card(s, xs[1], y, w, Inches(3.0), "Design the state first", [
        "Multi-turn chat that edits a plan",
        "Human approval before an action",
        "Long-running work that must resume",
        "Many users at once, each with their own state"], accent=CORAL)
    band(s, y + Inches(3.3), "Pick the framework after you can draw the state. If you can't draw it, no framework will save you.",
         accent=ACC)
    notes(s, "WHEN (4 min). End on the design principle, not the framework.")


def s39_exercises(deck):
    s = deck.slide()
    title(s, "Practice, and office hours", eyebrow_text="After class", accent=ACC)
    y = bullets(s, M_L, BODY_Y, CONTENT_W, [
        "Branching: store the Dubai \"what if\" as an alternative so it doesn't overwrite Goa.",
        "Break the intake: \"make it cheaper\". Which field changes? Write a check that catches it.",
        "Scope memory per traveller with memory.scope(...). Does the leak go away?",
        "Run approach B for 8 turns and plot tokens per turn.",
        "Add a book step that only runs after the traveller types \"confirm\".",
    ], accent=ACC, step=Inches(0.56))
    card(s, M_L, y + Inches(0.2), CONTENT_W, Inches(1.0), "Office hours", [
        "Bring a failing cell, an exercise, or a crew idea from your own work. Doubt clearing first, then networking."],
        accent=VIOLET)
    notes(s, "EXERCISES (2 min). All five are at the end of notebook 02.")


def s40_qna(deck):
    s = qna(deck, ["30 minutes. Then office hours."],
            ["Is CrewAI memory ever the right tool?", "Could a crew own its own state?",
             "What would you put in TripState for your app?"], ACC)
    notes(s, "Q&A (30 min).")
