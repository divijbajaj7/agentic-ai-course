"""Week 11 · Session 2 — multi-agent, guardrails, approvals, voice."""

from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

from theme import (AMBER, BG_DEEP, CORAL, CYAN, MINT, PANEL, PANEL_HI, STROKE, STROKE_HI, TEXT,
                   TEXT_DIM, TEXT_MUTE, VIOLET, BODY_Y, CONTENT_W, FONT_MONO, M_L, M_R, W,
                   SZ_BODY, SZ_BODY_SM, SZ_EYEBROW,
                   arrow, badge, card, code_block, cols, diag_box, label, rect, subtitle, table,
                   textbox, title, write, notes, _fill, _line)
from common import band, bullets, divider, qna, title_slide


def s24_title(deck):
    s = title_slide(deck, "Week 11  ·  Session 2 of 2", "From one agent to a team",
                    "Handoffs, guardrails, human approval — and a voice",
                    ["Yesterday's concierge, made safe enough to trust with a booking.",
                     "Notebooks: 02_multi_agent_guardrails · 03_voice_concierge"], CORAL)
    notes(s, """
OPEN (2 min). Start from yesterday's observed failure: v1 offered to book although its
instructions said it couldn't. Everything today is about moving enforcement out of the
prompt and into code.
""")


def s25_agenda(deck):
    s = deck.slide()
    title(s, "Two and a half hours", eyebrow_text="Agenda · Session 2", accent=CORAL)
    items = [
        ("0:00", "Recap: v1's four gaps", "10 min", "What yesterday's concierge got wrong", TEXT_DIM),
        ("0:10", "Handoffs", "30 min", "Specialist desks, multi-turn, customised handoffs", MINT),
        ("0:40", "Handoff or agent-as-tool?", "15 min", "The main design decision — with a live loop", MINT),
        ("0:55", "Guardrails", "30 min", "Input, output and tool guardrails, and three traps", AMBER),
        ("1:25", "Break", "15 min", "", TEXT_MUTE),
        ("1:40", "Human approval", "20 min", "Pause, approve, resume — hours later if needed", CORAL),
        ("2:00", "Capstone: Concierge v2", "15 min", "Everything from both days, in one system", VIOLET),
        ("2:15", "Voice", "15 min", "Speech APIs, VoicePipeline, and why realtime exists", CYAN),
    ]
    y = BODY_Y - Inches(0.1)
    for t, name, mins, blurb, accent in items:
        rect(s, M_L, y, CONTENT_W, Inches(0.58), fill=PANEL, line=STROKE)
        b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, M_L, y, Pt(3), Inches(0.58))
        _fill(b, accent); _line(b, None); b.shadow.inherit = False
        label(s, M_L + Inches(0.26), y + Inches(0.17), Inches(0.8), t, color=accent, size=SZ_BODY_SM,
              align=PP_ALIGN.LEFT, bold=True)
        _, tf = textbox(s, M_L + Inches(1.2), y + Inches(0.15), Inches(3.8), Inches(0.32))
        write(tf, name, size=SZ_BODY, color=TEXT, bold=True, space_after=0)
        _, tf = textbox(s, M_L + Inches(5.0), y + Inches(0.17), Inches(1.0), Inches(0.3))
        write(tf, mins, size=SZ_BODY_SM, color=accent, font=FONT_MONO, space_after=0)
        _, tf = textbox(s, M_L + Inches(6.1), y + Inches(0.17), CONTENT_W - Inches(6.3), Inches(0.32))
        write(tf, blurb, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
        y += Inches(0.64)
    notes(s, "AGENDA (1 min). Notebook 02 covers 0:10–2:15; notebook 03 is the voice finale.")


# ------------------------------------------------------------------ multi-agent

def s26_div_multi(deck):
    s = divider(deck, "05", "Handoffs · 45 minutes", "One agent becomes a team",
                "Small specialists, each with a narrow prompt and only the tools it needs.", accent=MINT)
    notes(s, "TRANSITION. Notebook 02, Parts 1–4.")


def s27_why_split(deck):
    s = deck.slide()
    title(s, "Why split one agent into several?", eyebrow_text="Part 1", accent=MINT)
    subtitle(s, "Fine at five tools. At fifty it breaks, for reasons you met in Week 10.")
    xs, w = cols(4, gap=Inches(0.26))
    for x, (head, body, accent) in zip(xs, [
        ("Tool choice degrades", "More tools, more similar descriptions to confuse.", CORAL),
        ("Context bloats", "Every tool schema is re-sent on every single turn.", AMBER),
        ("Instructions conflict", "\"Be brief\" for flights, \"be thorough\" for visas, in one prompt.", VIOLET),
        ("Ownership blurs", "When it's wrong, whose prompt do you fix?", CYAN),
    ]):
        card(s, x, BODY_Y + Inches(0.5), w, Inches(2.2), head, body, accent=accent, body_size=SZ_BODY_SM,
             pad=Inches(0.24))
    band(s, BODY_Y + Inches(3.0), "The fix is Week 10's multi-agent rung: a front desk and specialist desks.",
         accent=MINT)
    notes(s, "WHY (4 min). Ask the room which of the four they'd hit first in their own project.")


def s28_handoffs(deck):
    s = deck.slide()
    title(s, "A handoff transfers the conversation", eyebrow_text="Part 2", accent=MINT)
    fd_x = M_L + Inches(0.2)
    diag_box(s, fd_x, BODY_Y + Inches(1.1), Inches(2.3), Inches(0.9), "Front Desk\n(routes only)",
             accent=MINT, fill=PANEL_HI, size=Pt(12))
    desks = [("Flights Desk", "search · book"), ("Hotels Desk", "search · book"), ("Visa Desk", "check_visa")]
    dx = M_L + Inches(3.6)
    for i, (name, tools) in enumerate(desks):
        dy = BODY_Y + Inches(0.2) + i * Inches(1.05)
        diag_box(s, dx, dy, Inches(2.4), Inches(0.8), f"{name}\n{tools}", accent=STROKE_HI, size=Pt(11))
        arrow(s, fd_x + Inches(2.3), BODY_Y + Inches(1.55), dx, dy + Inches(0.4), color=MINT, pt=1.2)
    label(s, fd_x, BODY_Y + Inches(2.15), Inches(2.3), "transfer_to_<desk>()", color=MINT, size=Pt(10),
          bold=True)
    x2 = M_L + Inches(6.5)
    w2 = W - M_R - x2
    label(s, x2, BODY_Y + Inches(0.15), w2, "WHAT TO KNOW", color=TEXT_MUTE, size=SZ_EYEBROW,
          align=PP_ALIGN.LEFT, bold=True)
    bullets(s, x2, BODY_Y + Inches(0.5), w2, [
        "A handoff is just a tool named transfer_to_<agent>. The model picks it like any tool.",
        "The specialist takes over and answers the user directly.",
        "Next turn: start from result.last_agent, not the front desk.",
        "Give desks a hand-back to the front desk for off-topic follow-ups.",
    ], accent=MINT, size=SZ_BODY_SM, step=Inches(0.7))
    band(s, BODY_Y + Inches(3.4), "Live: turn 2 went straight to Flights. Turn 3, a hotel question, was handed back.",
         accent=MINT)
    notes(s, """
HANDOFFS (12 min). Run Part 2. Print RECOMMENDED_PROMPT_PREFIX once so they see it's
just prompt text explaining the multi-agent setup.

The multi-turn cell is the one to linger on: result.last_agent keeps the conversation
with the specialist. Remember this — it causes the guardrail trap later.
""")


def s29_custom_handoff(deck):
    s = deck.slide()
    title(s, "Customising the moment of transfer", eyebrow_text="Part 3 · handoff()", accent=MINT)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.1), w, Inches(3.2), [
        "class Escalation(BaseModel):",
        "    reason: str",
        "    urgency: str",
        "",
        "handoff(",
        "    visa_desk,",
        "    on_handoff=log_visa_escalation,",
        "    input_type=Escalation,",
        "    input_filter=handoff_filters.remove_all_tools,",
        ")",
    ], size=Pt(11))
    y = BODY_Y + Inches(0.1)
    for head, body, accent in [
        ("on_handoff", "your code runs at the transfer: log it, prefetch data, open a ticket", MINT),
        ("input_type", "the model states WHY, as structured data — live: urgency=high", AMBER),
        ("input_filter", "choose what history the specialist inherits — context engineering at the seam", VIOLET),
    ]:
        card(s, xs[1], y, w, Inches(1.0), head, body, accent=accent, body_size=SZ_BODY_SM, pad=Inches(0.2))
        y += Inches(1.1)
    notes(s, "CUSTOMISE (6 min). The handoff log proves your code ran at the moment of transfer.")


def s30_handoff_vs_tool(deck):
    s = deck.slide()
    title(s, "Handoff or agent-as-tool?", eyebrow_text="Part 4 · the key design decision", accent=MINT)
    badge(s, W - M_R - Inches(1.6), Inches(0.66), "photograph this", color=MINT)
    y = table(s, M_L, BODY_Y - Inches(0.05), CONTENT_W,
              ["", "handoffs=[...]", "tools=[agent.as_tool()]"],
              [["Who answers the user", "the specialist", "the original agent"],
               ["Control", "transfers", "stays with the manager"],
               ["Several specialists in one turn", "awkward: a chain of hops", "yes, even in parallel"],
               ["Week 10 pattern", "router / decentralised", "orchestrator / manager"],
               ["Live: all three in one message", "LOOPED — 9 search_flights calls",
                "3 specialists in parallel, one answer"]],
              col_ratios=[1.2, 1.2, 1.3], row_h=Inches(0.52), accent=MINT, size=Pt(12))
    band(s, y + Inches(0.3), "Handoff when the conversation should move. Agent-as-tool when you need an answer "
                             "and want to stay in charge.", accent=MINT, h=Inches(0.85))
    notes(s, """
DECISION (15 min). The last row is real output. With handoffs, the request landed on the
Flights Desk, which could only do a third of it and had nowhere to send the rest — so it
called search_flights nine times until max_turns stopped it. Week 10's "looped on one
tool", caused by design.

The fix is the same as Part 2: give desks a way back, and tell them what to do with
requests outside their lane. Some runs give a partial answer instead of looping — show
whichever you get.
""")


# ------------------------------------------------------------------ guardrails

def s31_div_guard(deck):
    s = divider(deck, "06", "Guardrails · 30 minutes", "Instructions are requests. Guardrails enforce.",
                "Checks that run alongside the agent — and can stop the run.", accent=AMBER)
    notes(s, "TRANSITION. Notebook 02, Part 5.")


def s32_three_guardrails(deck):
    s = deck.slide()
    title(s, "Three guardrails, three places", eyebrow_text="Part 5", accent=AMBER)
    y = table(s, M_L, BODY_Y + Inches(0.05), CONTENT_W,
              ["Guardrail", "Checks", "On trip", "Our concierge"],
              [["@input_guardrail", "the user's message", "raises InputGuardrailTripwireTriggered",
                "passport numbers, off-topic requests"],
               ["@output_guardrail", "the agent's final answer", "raises OutputGuardrailTripwireTriggered",
                "\"your visa is guaranteed\""],
               ["@tool_input_guardrail", "one tool call's arguments", "rejects the call, tells the model why",
                "a travel date in the past"]],
              col_ratios=[1.0, 1.0, 1.4, 1.3], row_h=Inches(0.7), accent=AMBER, size=Pt(12))
    xs, w = cols(2, gap=Inches(0.4))
    for x, (head, body, accent) in zip(xs, [
        ("The cheapest guardrail isn't an LLM",
         "Passport numbers have a shape. A regex catches them in microseconds, free and deterministic. "
         "Try the boring check first.", MINT),
        ("run_in_parallel: speed vs safety",
         "True (default): starts with the agent — fast, but tokens and tool calls may already be spent. "
         "False: finish checking first. Use False when tools have side effects.", CORAL),
    ]):
        card(s, x, y + Inches(0.3), w, Inches(1.55), head, body, accent=accent, body_size=SZ_BODY_SM,
             pad=Inches(0.24))
    notes(s, """
GUARDRAILS (15 min). Run all four messages through the guarded desk. The guardrail detects;
your code decides the response — a refusal, a redaction prompt, or a human.

The output guardrail demo uses an agent told to promise visas are guaranteed. It gets
stopped before the traveller sees it.
""")


def s33_false_positive(deck):
    s = deck.slide()
    title(s, "A guardrail is a classifier", eyebrow_text="Part 5 · what happened live", accent=AMBER)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.1), w, Inches(2.4), [
        "PASSED   'Help me find a hotel in Goa...'",
        "BLOCKED  'My passport is Z1234567...'",
        "BLOCKED  'Write my college essay...'",
        "BLOCKED  'hi!'          <- false positive",
    ], size=Pt(11.5))
    rect(s, xs[1], BODY_Y + Inches(0.1), w, Inches(2.4), fill=PANEL_HI, line=AMBER)
    _, tf = textbox(s, xs[1] + Inches(0.3), BODY_Y + Inches(0.32), w - Inches(0.6), Inches(2.0))
    write(tf, [("The checker's instructions said greetings are fine.", {"bold": True, "color": TEXT}),
               ("The cheapest model ignored that line and blocked \"hi!\". A guardrail that blocks "
                "\"hi\" is a broken product, not a safe one.", {"color": TEXT_DIM})],
          size=SZ_BODY_SM, space_after=Pt(10))
    band(s, BODY_Y + Inches(2.8), "Guardrails need an eval set too — Week 10's evaluate(). "
                                  "Fix with a stronger model, few-shot examples, or a rule that passes greetings.",
         accent=AMBER, h=Inches(0.8))
    notes(s, """
FALSE POSITIVE (5 min). This is real output from building the notebook, and it's
non-deterministic — you may or may not see it live. Either way, make the point: every
LLM-based check is a classifier with a false-positive rate, and you only know it by
measuring.
""")


def s34_traps(deck):
    s = deck.slide()
    title(s, "Three traps we fell into building this", eyebrow_text="Part 7 · read before you ship",
          accent=CORAL)
    badge(s, W - M_R - Inches(1.6), Inches(0.66), "photograph this", color=CORAL)
    xs, w = cols(3, gap=Inches(0.28))
    for x, (n, head, what, fix) in zip(xs, [
        ("1", "Guardrails only run on the first agent",
         "We continued turns from result.last_agent. From turn 2, every message started at a desk — "
         "the front desk's guardrails never ran. A passport number went straight through.",
         "Put the guardrails on every agent that can start a turn."),
        ("2", "Guardrails see the whole history",
         "With a session, one old passport number tripped every later turn. Checking only the new "
         "message then blocked \"book the evening one\".",
         "Scope each check: regex → new message; topic → last few turns."),
        ("3", "Blocked ≠ not stored",
         "The guardrail stopped the agent, but the passport number was already saved in the session.",
         "Remove it: await session.pop_item() in the handler."),
    ]):
        rect(s, x, BODY_Y + Inches(0.1), w, Inches(4.2), fill=PANEL, line=CORAL)
        _, tf = textbox(s, x + Inches(0.26), BODY_Y + Inches(0.3), w - Inches(0.52), Inches(0.8))
        write(tf, [(n, {"size": Pt(24), "color": CORAL, "bold": True}),
                   (head, {"size": Pt(14), "color": TEXT, "bold": True})], space_after=Pt(4))
        _, tf = textbox(s, x + Inches(0.26), BODY_Y + Inches(1.6), w - Inches(0.52), Inches(1.6))
        write(tf, what, size=Pt(11), color=TEXT_DIM, space_after=0)
        _, tf = textbox(s, x + Inches(0.26), BODY_Y + Inches(3.35), w - Inches(0.52), Inches(0.8))
        write(tf, "→ " + fix, size=Pt(11), color=MINT, bold=True, space_after=0)
    notes(s, """
TRAPS (8 min) — the most valuable slide of the day. All three happened while building the
capstone, and the code looked protected every time.

Trap 1 is the one to hammer. The multi-turn pattern from Part 2 is correct and efficient —
and it silently skips your front door. Security checks belong wherever a turn can begin,
not where you'd like conversations to begin.
""")


# ------------------------------------------------------------------ humans, voice

def s35_div_humans(deck):
    s = divider(deck, "07", "Approval, capstone, voice · 50 minutes", "Humans, and a voice",
                "The irreversible step waits for a person. Then the concierge learns to talk.", accent=CORAL)
    notes(s, "TRANSITION. After the break. Notebook 02 Parts 6–7, then notebook 03.")


def s36_approvals(deck):
    s = deck.slide()
    title(s, "Pause, approve, resume", eyebrow_text="Part 6 · needs_approval", accent=CORAL)
    steps = [("1", "model calls\nbook_flight", MINT), ("2", "run PAUSES\nnothing booked", CORAL),
             ("3", "human sees the\nexact arguments", AMBER), ("4", "approve / reject\n→ resume", VIOLET)]
    xs, w = cols(4, gap=Inches(0.4))
    for i, (x, (n, t, accent)) in enumerate(zip(xs, steps)):
        diag_box(s, x, BODY_Y + Inches(0.2), w, Inches(1.0), t, accent=accent, fill=PANEL_HI, size=Pt(12))
        if i < 3:
            arrow(s, x + w, BODY_Y + Inches(0.7), x + w + Inches(0.4), BODY_Y + Inches(0.7), color=STROKE_HI)
    xs2, w2 = cols(2, gap=Inches(0.5))
    code_block(s, xs2[0], BODY_Y + Inches(1.55), w2, Inches(2.4), [
        "@function_tool(needs_approval=True)",
        "def book_flight(flight_id, passenger_name): ...",
        "",
        "result = await Runner.run(desk, \"Book QP-1375\")",
        "state = result.to_state()",
        "for item in result.interruptions:",
        "    state.approve(item)      # or state.reject(item)",
        "await Runner.run(desk, state)",
    ], size=Pt(10.5))
    bullets(s, xs2[1], BODY_Y + Inches(1.7), w2, [
        "final_output is None while paused; the booking list stays empty.",
        "to_state().to_string() → store it; approve hours later, in another process.",
        "Reject, and the model is told \"not approved\" — it explains, doesn't retry.",
        "Tell the model the gate exists, or it asks \"shall I book?\" in chat instead.",
    ], accent=CORAL, size=SZ_BODY_SM, step=Inches(0.58))
    notes(s, """
APPROVALS (12 min). Run the approval cell and answer y, then n on a second run. Then the
serialise cell: a 10 KB string is the whole paused run — that's what makes Slack-button
approvals possible.

The last bullet is a real lesson: with vague instructions the model asked for confirmation
in chat instead of calling the tool, so the gate never fired.
""")


def s37_conditional(deck):
    s = deck.slide()
    title(s, "Not every call needs a human", eyebrow_text="Part 6 · conditional approval", accent=CORAL)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.1), w, Inches(2.2), [
        "async def pricey(ctx, params, call_id) -> bool:",
        '    return params["price_per_night_inr"] > 8000',
        "",
        "@function_tool(needs_approval=pricey)",
        "def book_hotel(hotel_id, nights,",
        "               price_per_night_inr): ...",
    ], size=Pt(11))
    code_block(s, xs[1], BODY_Y + Inches(0.1), w, Inches(2.2), [
        "booked instantly     <- H-GOA-2 at 3,800",
        "PAUSED for approval  <- H-DXB-1 at 11,200",
    ], size=Pt(11.5))
    band(s, BODY_Y + Inches(2.6), "Week 10: \"gate on irreversibility, not importance\" — now one argument. "
                                  "Put humans where the risk is, not everywhere.", accent=CORAL, h=Inches(0.8))
    notes(s, "CONDITIONAL (5 min). Every gate costs latency and goodwill. Buy them where there's no undo.")


def s38_capstone(deck):
    s = deck.slide()
    title(s, "Concierge v2: both days, one system", eyebrow_text="Part 7 · capstone", accent=VIOLET)
    code_block(s, M_L, BODY_Y + Inches(0.05), CONTENT_W, Inches(3.55), [
        "YOU   Hi! I'm Asha, planning a Goa trip from Bangalore on 2026-10-02.",
        "DESK  [Front Desk]   Hi Asha! Flights, hotels or visa?",
        "YOU   What flights are there? I prefer evenings.",
        "DESK  [Flights Desk] Akasa Air at 18:30, INR 3,890.",
        "YOU   Book the evening one for Asha Rao.",
        "      APPROVAL NEEDED  book_flight  QP-1375  Asha Rao   -> y",
        "YOU   My passport number is Z1234567 if you need it.",
        "DESK  [guardrail: no_passport_numbers] Please don't share passport numbers in chat.",
        "YOU   Now a hotel in Goa under 6000 for 3 nights — book the cheapest.",
        "DESK  [Hotels Desk]  Booked Fontainhas Heritage Stay. (under the approval threshold)",
        "YOU   Can you also help me with my maths homework?",
        "DESK  [guardrail: travel_only] I can only help with travel.",
    ], size=Pt(10.5))
    band(s, BODY_Y + Inches(3.85), "Handoffs · approval · two guardrails · memory · one trace. Real output, verified run.",
         accent=VIOLET, h=Inches(0.6))
    notes(s, "CAPSTONE (15 min). Run it, answer y at the approval, then open its trace.")


def s39_voice(deck):
    s = deck.slide()
    title(s, "Voice is just input and output", eyebrow_text="Notebook 03", accent=CYAN)
    stages = [("your voice", STROKE_HI), ("speech-to-text\ngpt-4o-transcribe", CYAN),
              ("the SAME agent\ntools, handoffs, guardrails", VIOLET), ("text-to-speech\ngpt-4o-mini-tts", CYAN),
              ("its voice", STROKE_HI)]
    xs, w = cols(5, gap=Inches(0.3))
    for i, (x, (t, accent)) in enumerate(zip(xs, stages)):
        diag_box(s, x, BODY_Y + Inches(0.2), w, Inches(1.0), t, accent=accent,
                 fill=PANEL_HI if i == 2 else PANEL, size=Pt(11))
        if i < 4:
            arrow(s, x + w, BODY_Y + Inches(0.7), x + w + Inches(0.3), BODY_Y + Inches(0.7), color=STROKE_HI)
    xs2, w2 = cols(2, gap=Inches(0.5))
    bullets(s, xs2[0], BODY_Y + Inches(1.6), w2, [
        "whisper-1 still works; gpt-4o-transcribe is the current model.",
        "Voice rules in the prompt: no lists, no symbols, two short sentences.",
        "VoicePipeline streams the reply back as audio chunks.",
        "Handoffs work unchanged: the caller reached the Hotels Desk by voice.",
    ], accent=CYAN, size=SZ_BODY_SM, step=Inches(0.58))
    code_block(s, xs2[1], BODY_Y + Inches(1.55), w2, Inches(2.0), [
        "pipeline = VoicePipeline(",
        "    workflow=SingleAgentVoiceWorkflow(agent))",
        "result = await pipeline.run(",
        "    AudioInput(buffer=pcm, frame_rate=24000))",
        "async for e in result.stream(): ...",
    ], size=Pt(10.5))
    notes(s, """
VOICE (8 min). No microphone needed: the notebook generates the traveller's question with
TTS. voice_live.py does it from a real mic for your own demo.

Play the question, then the answer. The reply says "six thirty in the evening" and "three
thousand eight hundred and ninety rupees" because of the voice rules in the instructions.
""")


def s40_latency(deck):
    s = deck.slide()
    title(s, "Where the time goes", eyebrow_text="Notebook 03 · measured", accent=CYAN)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.1), w, Inches(2.3), [
        "speech-to-text          1.5s  ████████",
        "agent (model + tools)   2.8s  ████████████████",
        "text-to-speech          2.4s  ██████████████",
        "by hand, total          6.7s",
        "pipeline, first audio   6.3s",
    ], size=Pt(11))
    rect(s, xs[1], BODY_Y + Inches(0.1), w, Inches(2.3), fill=PANEL_HI, line=CYAN)
    _, tf = textbox(s, xs[1] + Inches(0.3), BODY_Y + Inches(0.3), w - Inches(0.6), Inches(1.9))
    write(tf, [("Streaming barely helped.", {"bold": True, "color": CYAN, "size": SZ_BODY}),
               ("It only speeds up speaking. Most of the wait comes before the first word exists: "
                "transcription, a model call, a tool call, another model call. Humans notice a pause "
                "after about half a second.", {"color": TEXT_DIM, "size": SZ_BODY_SM})],
          space_after=Pt(8))
    y = table(s, M_L, BODY_Y + Inches(2.65), CONTENT_W,
              ["", "Chained · VoicePipeline", "Speech-to-speech · RealtimeAgent"],
              [["Latency", "seconds", "sub-second"],
               ["Text in between", "yes — guardrails, logs, evals still work", "harder to inspect"],
               ["Good for", "voice notes, IVR, assistants that can wait", "live phone calls"]],
              col_ratios=[0.7, 1.4, 1.4], row_h=Inches(0.4), accent=CYAN, size=Pt(11))
    notes(s, """
LATENCY (5 min). This is honest measured output. The lesson: chained voice is simple and
inspectable but slow; gpt-realtime via RealtimeAgent is fast but needs live audio streams
(browser or phone) and is harder to guard. Pick by latency tolerance.
""")


def s41_recap(deck):
    s = deck.slide()
    title(s, "Week 11 in one slide", eyebrow_text="Recap", accent=VIOLET)
    xs, w = cols(2, gap=Inches(0.5))
    for x, (head, items, accent) in zip(xs, [
        ("The SDK", ["Agent + Runner: your Week 10 loop, packaged",
                     "@function_tool: docstring and type hints → schema",
                     "Hosted tools, agents-as-tools, MCP in one line",
                     "Sessions for memory; context for data the model never sees",
                     "Tracing on by default; processors for your own logs"], VIOLET),
        ("Making it safe", ["Handoff to move a conversation; as_tool to stay in charge",
                            "Guardrails enforce; instructions only request",
                            "Guardrails are classifiers — they need evals",
                            "Guard every agent that can start a turn",
                            "needs_approval where there's no undo"], CORAL),
    ]):
        rect(s, x, BODY_Y + Inches(0.1), w, Inches(3.8), fill=PANEL, line=STROKE)
        label(s, x + Inches(0.3), BODY_Y + Inches(0.32), w - Inches(0.6), head, color=accent, size=Pt(18),
              align=PP_ALIGN.LEFT, bold=True, h=Inches(0.4))
        bullets(s, x + Inches(0.34), BODY_Y + Inches(0.95), w - Inches(0.6), items, accent=accent,
                size=SZ_BODY_SM, step=Inches(0.56))
    band(s, BODY_Y + Inches(4.15), "Same loop as Week 10. Next week, LangChain — and the loop moves into a graph.",
         accent=VIOLET, h=Inches(0.6))
    notes(s, "RECAP (3 min).")


def s42_qna(deck):
    qna(deck, ["Both notebooks and voice_live.py are in week11/. Run the capstone at home and break it.",
               "Before LangChain: add a refunds desk whose cancel tool needs approval above a fee."],
        ["“Handoffs or one big agent for my use case?”", "“How do I test guardrails?”",
         "“Can this run on a phone line?”"], CORAL)
