"""Week 11 · Session 1 — OpenAI Agents SDK foundations."""

from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

from theme import (AMBER, BG_DEEP, CORAL, CYAN, CYAN_DEEP, MINT, PANEL, PANEL_HI, STROKE,
                   STROKE_HI, TEXT, TEXT_DIM, TEXT_MUTE, VIOLET, BODY_Y, CONTENT_W, FONT_MONO,
                   M_L, M_R, W, SZ_BODY, SZ_BODY_SM, SZ_EYEBROW, SZ_LABEL,
                   arrow, badge, card, code_block, cols, diag_box, label, loop_arrow, rect,
                   subtitle, table, textbox, title, write, notes, _fill, _line)
from common import band, bullets, divider, qna, title_slide

ASSETS = None


# ------------------------------------------------------------------ open

def s01_title(deck):
    s = title_slide(deck, "Week 11  ·  Session 1 of 2", "OpenAI Agents SDK",
                    "The loop you built last week, packaged",
                    ["Six primitives, one travel concierge, built live from an empty notebook.",
                     "Session 2 tomorrow: multi-agent, guardrails, approvals — and voice."],
                    VIOLET)
    notes(s, """
OPEN (2 min). One sentence frame: last week you built an agent by hand; this week you get
the same thing as a framework, and you'll recognise every part of it.

Ask who re-ran Week 10's notebook at home. The ones who did will get the most out of the
mapping table in five minutes.
""")


def s02_roadmap(deck):
    s = deck.slide()
    title(s, "Where this sits", eyebrow_text="The arc", accent=VIOLET)
    subtitle(s, "Last week you built the loop by hand. From here on, frameworks hide it — and you know what they hide.")

    phases = [
        ("Week 10", "Agentic AI + MCP", MINT, ["The loop, by hand", "Patterns, context, evals", "MCP + FastMCP"], "done"),
        ("Week 11", "OpenAI Agents SDK", VIOLET, ["The loop, packaged", "Multi-agent, guardrails", "Approvals, voice"], "now"),
        ("Next", "LangChain", CYAN, ["Components, LCEL", "create_agent, RAG", "LangChain + MCP"], ""),
        ("After", "LangGraph", AMBER, ["State, nodes, edges", "Interrupts, memory", "Teams of agents"], ""),
    ]
    xs, w = cols(4, gap=Inches(0.28))
    y = BODY_Y + Inches(0.46)
    for i, (x, (wk, name, accent, items, tag)) in enumerate(zip(xs, phases)):
        hi = tag == "now"
        rect(s, x, y, w, Inches(3.3), fill=PANEL_HI if hi else PANEL, line=accent if hi else STROKE,
             line_pt=1.5 if hi else 1)
        b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, Pt(4 if hi else 3))
        _fill(b, accent); _line(b, None); b.shadow.inherit = False
        label(s, x + Inches(0.26), y + Inches(0.3), w - Inches(0.52), wk.upper(), color=accent,
              size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
        _, tf = textbox(s, x + Inches(0.26), y + Inches(0.66), w - Inches(0.52), Inches(0.8))
        write(tf, name, size=Pt(17), color=TEXT, bold=True, space_after=0)
        _, tf = textbox(s, x + Inches(0.26), y + Inches(1.5), w - Inches(0.52), Inches(1.3))
        write(tf, [f"· {t}" for t in items], size=Pt(11), color=TEXT_DIM, space_after=Pt(5))
        if tag:
            badge(s, x + Inches(0.26), y + Inches(2.74), "you are here" if hi else tag,
                  color=VIOLET if hi else MINT)
        if i < 3:
            arrow(s, x + w + Inches(0.02), y + Inches(1.6), x + w + Inches(0.24), y + Inches(1.6),
                  color=STROKE_HI, pt=1.25)
    band(s, y + Inches(3.6), "Why this order: the SDK is the smallest possible step from your hand-written loop. "
                             "LangChain v1 then leads straight into LangGraph.", accent=VIOLET)
    notes(s, """
ARC (2 min). Say why the SDK comes first, because someone will ask: it is the thinnest
framework over exactly the loop they wrote, so it's the gentlest first abstraction.
LangChain is a large component library; LangGraph is where serious agent control flow
lives. We go small → large.
""")


def s03_agenda(deck):
    s = deck.slide()
    title(s, "Two and a half hours", eyebrow_text="Agenda · Session 1", accent=VIOLET)
    items = [
        ("0:00", "The bridge", "15 min", "Week 10 → SDK, one row at a time", MINT),
        ("0:15", "What the SDK is", "20 min", "Six primitives, and where it sits next to LangChain", VIOLET),
        ("0:35", "Hands-on 1 · one agent", "30 min", "Agent + Runner, instructions, structured output, streaming", CYAN),
        ("1:05", "Hands-on 2 · tools", "30 min", "Function tools, hosted tools, agents as tools, MCP", CYAN),
        ("1:35", "Break", "15 min", "", TEXT_MUTE),
        ("1:50", "Hands-on 3 · memory and context", "25 min", "Sessions, multi-turn, context vs prompt", AMBER),
        ("2:15", "Tracing, and what's missing", "15 min", "The dashboard, a custom processor, tomorrow's gaps", CORAL),
    ]
    y = BODY_Y - Inches(0.08)
    for t, name, mins, blurb, accent in items:
        rect(s, M_L, y, CONTENT_W, Inches(0.62), fill=PANEL, line=STROKE)
        b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, M_L, y, Pt(3), Inches(0.62))
        _fill(b, accent); _line(b, None); b.shadow.inherit = False
        label(s, M_L + Inches(0.26), y + Inches(0.19), Inches(0.8), t, color=accent, size=SZ_BODY_SM,
              align=PP_ALIGN.LEFT, bold=True)
        _, tf = textbox(s, M_L + Inches(1.2), y + Inches(0.17), Inches(3.8), Inches(0.32))
        write(tf, name, size=SZ_BODY, color=TEXT, bold=True, space_after=0)
        _, tf = textbox(s, M_L + Inches(5.0), y + Inches(0.19), Inches(1.0), Inches(0.3))
        write(tf, mins, size=SZ_BODY_SM, color=accent, font=FONT_MONO, space_after=0)
        _, tf = textbox(s, M_L + Inches(6.1), y + Inches(0.19), CONTENT_W - Inches(6.3), Inches(0.32))
        write(tf, blurb, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
        y += Inches(0.7)
    notes(s, """
AGENDA (1 min). Almost everything after 0:35 happens in 01_agents_sdk_foundations.ipynb.
Slides mark the sections; the notebook is the lesson.
""")


# ------------------------------------------------------------------ bridge

def s04_div_bridge(deck):
    s = divider(deck, "01", "The bridge · 15 minutes", "You already built this",
                "Every part of the Agents SDK has a twin in last week's notebook.", accent=MINT)
    notes(s, "TRANSITION. Put Week 10's run_agent() cell on screen next to this slide if you can.")


def s05_mapping(deck):
    s = deck.slide()
    title(s, "Week 10, row by row", eyebrow_text="The mapping", accent=MINT)
    badge(s, W - M_R - Inches(1.6), Inches(0.66), "photograph this", color=MINT)
    y = table(s, M_L, BODY_Y - Inches(0.05), CONTENT_W,
              ["You wrote this in Week 10", "The Agents SDK gives you", "Where today"],
              [["the run_agent() while loop", "Runner.run()", "Part 1"],
               ["TOOLS schema + DISPATCH dict", "@function_tool", "Part 5"],
               ["max_steps", "max_turns", "Part 12"],
               ["messages list / Conversation class", "Session", "Part 9"],
               ["your trace() printer", "built-in tracing + processors", "Part 11"],
               ["to_openai() + call_tool() MCP bridge", "mcp_servers=[...]", "Part 8"],
               ["the input() gate on send_email", "needs_approval=True", "tomorrow"],
               ["router / multi-agent patterns", "handoffs · agents as tools", "tomorrow"],
               ["summarise-and-drop", "OpenAIResponsesCompactionSession", "Part 9"]],
              col_ratios=[1.35, 1.35, 0.55], row_h=Inches(0.44), accent=MINT, size=Pt(12))
    band(s, y + Inches(0.12), "Nothing here is new. It's the same loop — with the plumbing done for you.",
         accent=MINT, h=Inches(0.6))
    notes(s, """
THE BRIDGE (8 min). The most important slide of the day. Go row by row and, for each, say
what they typed last week. The goal is that nobody experiences the SDK as magic.

Pause on the approval row and the summarise-and-drop row: those were ten-line features
last week and they are one argument now. That's the value of a framework, stated honestly.
""")


def s06_primitives(deck):
    s = deck.slide()
    title(s, "Six primitives, and a trace", eyebrow_text="What the SDK is", accent=VIOLET)
    subtitle(s, "Deliberately small. If you learn these six, you've learned the SDK.")
    items = [
        ("Agent", "an LLM + instructions + tools. The *what*.", VIOLET),
        ("Runner", "the loop: call model, run tools, repeat, stop. The *how*.", CYAN),
        ("Tools", "your functions, hosted tools, other agents, MCP servers.", MINT),
        ("Handoffs", "transfer the conversation to another agent.", AMBER),
        ("Guardrails", "checks that run alongside and can stop a run.", CORAL),
        ("Sessions", "memory across turns, stored for you.", TEXT_DIM),
    ]
    xs, w = cols(3, gap=Inches(0.3))
    y = BODY_Y + Inches(0.44)
    for i, (name, body, accent) in enumerate(items):
        x = xs[i % 3]
        yy = y + (i // 3) * Inches(1.58)
        card(s, x, yy, w, Inches(1.38), name, body, accent=accent, body_size=SZ_BODY_SM, pad=Inches(0.26))
    band(s, y + Inches(3.3), "+ Tracing on by default: every model call, tool call and handoff, "
                             "recorded and viewable at platform.openai.com/traces.", accent=VIOLET)
    notes(s, """
PRIMITIVES (6 min). Draw Agent and Runner as two boxes on the board, then attach the other
four to them. Today covers Agent, Runner, Tools and Sessions. Tomorrow covers Handoffs and
Guardrails.

The honest pitch for the SDK: it's small enough to hold in your head, and it's the most
direct path from "an OpenAI call" to "an agent". The honest limitation: it's designed
around OpenAI models first, although it can run others through LiteLLM.
""")


def s07_landscape(deck):
    s = deck.slide()
    title(s, "Where it sits", eyebrow_text="An honest comparison", accent=VIOLET)
    y = table(s, M_L, BODY_Y + Inches(0.05), CONTENT_W,
              ["", "OpenAI Agents SDK", "LangChain (v1)", "LangGraph", "CrewAI"],
              [["Mental model", "agents + a loop", "components + create_agent", "a state graph", "a crew of roles"],
               ["Size", "small (~6 ideas)", "large library", "medium, low-level", "small"],
               ["Control flow", "model-driven", "model-driven", "you draw it", "process-driven"],
               ["Best at", "fast path from API to agent", "integrations, RAG", "complex, durable workflows", "role-play teams"],
               ["Models", "OpenAI first, others via LiteLLM", "any", "any", "any"],
               ["We cover it", "this week", "next", "after that", "—"]],
              col_ratios=[0.9, 1.2, 1.15, 1.1, 0.95], row_h=Inches(0.56), accent=VIOLET, size=Pt(11.5))
    band(s, y + Inches(0.2), "Same agent loop underneath all four. You're choosing ergonomics, not a different idea.",
         accent=VIOLET)
    notes(s, """
LANDSCAPE (5 min). Pre-empt "which one should I use": it depends on how much control flow
you want to draw yourself. The SDK lets the model drive; LangGraph makes you draw the graph.
Most production teams end up using two of these, not one.
""")


# ------------------------------------------------------------------ one agent

def s08_div_agent(deck):
    s = divider(deck, "02", "Hands-on 1 · 30 minutes", "One agent, done properly",
                "Agent, Runner, instructions, structured output, streaming.", accent=CYAN)
    notes(s, "TRANSITION. Open 01_agents_sdk_foundations.ipynb. Parts 1–4.")


def s09_agent_runner(deck):
    s = deck.slide()
    title(s, "Agent is the what. Runner is the how.", eyebrow_text="Part 1", accent=CYAN)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.1), w, Inches(3.0), [
        "from agents import Agent, Runner",
        "concierge = Agent(",
        '    name="Travel Concierge",',
        '    instructions="You are a travel concierge...",',
        '    model="gpt-4.1-mini",',
        "    tools=[search_flights, search_hotels],",
        ")",
        "result = await Runner.run(concierge, \"Goa on 2 Oct?\")",
        "print(result.final_output)",
    ], size=Pt(11))
    rect(s, xs[0], BODY_Y + Inches(3.3), w, Inches(1.2), fill=PANEL, line=STROKE)
    _, tf = textbox(s, xs[0] + Inches(0.28), BODY_Y + Inches(3.44), w - Inches(0.56), Inches(1.0))
    write(tf, ["In a notebook: await Runner.run(...)", "In a script: Runner.run_sync(...)",
               "Streaming: Runner.run_streamed(...)"], size=SZ_BODY_SM, color=TEXT_DIM, font=FONT_MONO,
          space_after=Pt(4))

    label(s, xs[1], BODY_Y + Inches(0.1), w, "WHAT RUNNER.RUN DOES — YOUR WEEK 10 LOOP",
          color=TEXT_MUTE, size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    bx = xs[1] + Inches(0.55)
    bw = Inches(2.1)
    y = BODY_Y + Inches(0.6)
    for i, (t, accent) in enumerate([("call the model", VIOLET), ("run the tools it asked for", MINT),
                                     ("append the results", CYAN)]):
        diag_box(s, bx, y + i * Inches(0.95), bw * 2, Inches(0.62), t, accent=accent, fill=PANEL_HI, size=Pt(12))
        if i < 2:
            arrow(s, bx + bw, y + i * Inches(0.95) + Inches(0.62), bx + bw, y + (i + 1) * Inches(0.95),
                  color=STROKE_HI, pt=1.25)
    loop_arrow(s, bx, y, bw * 2, Inches(0.62) + Inches(1.9), None, color=CORAL, drop=Inches(0.3))
    label(s, bx, y + Inches(3.08), bw * 2, "repeat until a final answer — or max_turns", color=CORAL,
          size=Pt(11), bold=True)
    notes(s, """
PART 1 (8 min). Run the first cell, then show_run(result). The trace shows one model call
and no tools: pattern 1, the basic responder. Say that out loud; it stops people
thinking the SDK made it "agentic".

The loop diagram on the right is Week 10's slide 16 in miniature.
""")


def s10_instructions(deck):
    s = deck.slide()
    title(s, "Instructions can be a function", eyebrow_text="Part 2 · dynamic instructions", accent=CYAN)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.1), w, Inches(2.5), [
        "def concierge_instructions(ctx, agent) -> str:",
        '    today = datetime.now().strftime("%d %B %Y")',
        '    return f"Today is {today}.\\n\\n{RULES}"',
        "",
        "concierge = Agent(",
        "    instructions=concierge_instructions,",
        "    ...)",
    ], size=Pt(11))
    rect(s, xs[1], BODY_Y + Inches(0.1), w, Inches(2.5), fill=PANEL_HI, line=CYAN)
    _, tf = textbox(s, xs[1] + Inches(0.3), BODY_Y + Inches(0.34), w - Inches(0.6), Inches(2.1))
    write(tf, [("Week 10's wall, fixed without a tool", {"bold": True, "color": CYAN, "size": SZ_BODY}),
               ("The model couldn't tell you today's date. Now the date is in the prompt on every "
                "turn, recomputed each time.", {"color": TEXT_DIM, "size": SZ_BODY_SM}),
               ("Put what you already know into the instructions. Use a tool for what you have "
                "to go and fetch.", {"color": TEXT, "size": SZ_BODY_SM, "bold": True})],
          space_after=Pt(10))
    rect(s, M_L, BODY_Y + Inches(2.85), CONTENT_W, Inches(1.4), fill=PANEL, line=AMBER)
    _, tf = textbox(s, M_L + Inches(0.3), BODY_Y + Inches(3.05), CONTENT_W - Inches(0.6), Inches(1.1))
    write(tf, [("Try it live: \"How many days until Diwali?\"", {"bold": True, "color": AMBER}),
               ("It gets today right — and has to guess Diwali's date, and may guess wrong. The prompt "
                "fixed the fact you supplied. It did nothing for the one you didn't.",
                {"color": TEXT_DIM})], size=SZ_BODY_SM, space_after=Pt(6))
    notes(s, """
PART 2 (7 min). The six blocks from Week 10's system-prompt slide go straight into
instructions: show CONCIERGE_RULES and point at each block.

The Diwali question is the moment to run live. The model answers today's date correctly
and then confidently guesses a festival date. It's the cleanest demonstration of "the
prompt only fixes what you put in it".
""")


def s11_structured(deck):
    s = deck.slide()
    title(s, "An answer, or data?", eyebrow_text="Part 3 · structured output", accent=CYAN)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.1), w, Inches(3.1), [
        "class TripIdea(BaseModel):",
        "    destination: str",
        "    best_month: str",
        "    nights: int = Field(ge=1, le=14)",
        "    three_things_to_do: list[str]",
        "    rough_budget_inr: int",
        "",
        "planner = Agent(..., output_type=TripIdea)",
        "idea = (await Runner.run(planner, q)).final_output",
        "idea.nights      # an int, validated",
    ], size=Pt(11))
    label(s, xs[1], BODY_Y + Inches(0.1), w, "WEEK 10 → WEEK 11", color=TEXT_MUTE, size=SZ_EYEBROW,
          align=PP_ALIGN.LEFT, bold=True)
    bullets(s, xs[1], BODY_Y + Inches(0.5), w, [
        "Week 10's OUTPUT CONTRACT block asked for a format. output_type enforces one.",
        "final_output comes back as a typed Python object — no parsing, no regex.",
        "Field constraints (ge, le) are validated, so bad output fails loudly.",
        "Downstream code, a UI or another agent can consume it without guessing.",
    ], accent=CYAN, size=SZ_BODY_SM, step=Inches(0.66))
    band(s, BODY_Y + Inches(3.45), "Use output_type whenever code — not a human — reads the answer.",
         accent=CYAN)
    notes(s, "PART 3 (6 min). Then Part 4, streaming, in two minutes: show tokens arriving, move on.")


# ------------------------------------------------------------------ tools

def s12_div_tools(deck):
    s = divider(deck, "03", "Hands-on 2 · 30 minutes", "Four kinds of tools",
                "Your functions, OpenAI's hosted tools, other agents, and MCP servers.", accent=MINT)
    notes(s, "TRANSITION. Notebook Parts 5–8. The travel data is fake on purpose — say so.")


def s13_tool_kinds(deck):
    s = deck.slide()
    title(s, "Four kinds of tools, one list", eyebrow_text="Part 5–8", accent=MINT)
    y = table(s, M_L, BODY_Y + Inches(0.05), CONTENT_W,
              ["Kind", "How you add it", "Who runs it", "Our concierge uses it for"],
              [["Function tool", "@function_tool on a Python function", "your code", "search_flights, search_hotels"],
               ["Hosted tool", "WebSearchTool(), FileSearchTool()...", "OpenAI", "live weather — no Tavily key"],
               ["Agent as tool", "specialist.as_tool(...)", "another agent's loop", "the visa expert"],
               ["MCP server", "mcp_servers=[server]", "a separate process", "currency and plug-type facts"]],
              col_ratios=[0.8, 1.35, 0.85, 1.25], row_h=Inches(0.62), accent=MINT, size=Pt(12))
    rect(s, M_L, y + Inches(0.3), CONTENT_W, Inches(1.2), fill=PANEL, line=STROKE)
    _, tf = textbox(s, M_L + Inches(0.3), y + Inches(0.48), CONTENT_W - Inches(0.6), Inches(0.9))
    write(tf, [("The model can't tell them apart.", {"bold": True, "color": TEXT}),
               ("Each is a name, a description and a JSON schema — the three things you put in "
                "Week 10's SEARCH_TOOL dict. Who executes it is invisible to the model.",
                {"color": TEXT_DIM})], size=SZ_BODY_SM, space_after=Pt(6))
    notes(s, """
TOOLS OVERVIEW (3 min). Set up the next four slides with this table. The point to make:
four different mechanisms, one interface to the model.

Say plainly that flights, hotels and visas are simulated: small Python lists that the tools
filter. Real APIs would only change the body of the function.
""")


def s14_function_tool(deck):
    s = deck.slide()
    title(s, "Your docstring is the prompt", eyebrow_text="Part 5 · @function_tool", accent=MINT)
    xs, w = cols(2, gap=Inches(0.4))
    label(s, xs[0], BODY_Y + Inches(0.02), w, "YOU WRITE", color=TEXT_MUTE, size=SZ_EYEBROW,
          align=PP_ALIGN.LEFT, bold=True)
    code_block(s, xs[0], BODY_Y + Inches(0.32), w, Inches(3.0), [
        "@function_tool",
        "def search_flights(origin: str,",
        "                   destination: str,",
        "                   date: str) -> str:",
        '    """Search flights between two',
        "    airports on a given date.",
        "",
        "    Args:",
        '        origin: IATA code, e.g. "BLR".',
        '        destination: IATA code, e.g. "GOI".',
        "        date: YYYY-MM-DD.",
        '    """',
    ], size=Pt(10.5))
    label(s, xs[1], BODY_Y + Inches(0.02), w, "THE MODEL RECEIVES", color=TEXT_MUTE, size=SZ_EYEBROW,
          align=PP_ALIGN.LEFT, bold=True)
    code_block(s, xs[1], BODY_Y + Inches(0.32), w, Inches(3.0), [
        '"name": "search_flights",',
        '"description": "Search flights between',
        '   two airports on a given date.",',
        '"parameters": {',
        '  "origin": {"type": "string",',
        '     "description": "IATA code, e.g. BLR"},',
        '  "destination": {...},',
        '  "date": {...},',
        '  "required": [origin, destination, date],',
        '  "additionalProperties": false }',
    ], size=Pt(10.5))
    band(s, BODY_Y + Inches(3.55), "Type hints become the schema. The docstring — including every Args: line — "
                                   "becomes the description. A lazy docstring is a lazy prompt.", accent=MINT)
    notes(s, """
PART 5 (8 min). Print search_flights.params_json_schema live and put Week 10's hand-written
SEARCH_TOOL next to it. Same shape — generated.

Then run the flights+hotel question. It usually calls both tools in the same step:
parallel tool calls, handled by the Runner with no extra code.
""")


def s15_tool_errors(deck):
    s = deck.slide()
    title(s, "When a tool fails, the SDK says \"try again\"", eyebrow_text="Part 5 · errors", accent=CORAL)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.1), w, Inches(1.5), [
        "@function_tool",
        "def live_hotel_price(hotel_id: str) -> str:",
        '    raise TimeoutError("pricing API down")',
    ], size=Pt(11))
    label(s, xs[0], BODY_Y + Inches(1.8), w, "WHAT THE MODEL IS TOLD", color=TEXT_MUTE, size=SZ_EYEBROW,
          align=PP_ALIGN.LEFT, bold=True)
    rect(s, xs[0], BODY_Y + Inches(2.1), w, Inches(1.2), fill=BG_DEEP, line=CORAL)
    _, tf = textbox(s, xs[0] + Inches(0.26), BODY_Y + Inches(2.3), w - Inches(0.52), Inches(0.9))
    write(tf, "\"An error occurred while running the tool. Please try again. "
              "Error: pricing API down\"", size=SZ_BODY_SM, color=CORAL, font=FONT_MONO, space_after=0)
    label(s, xs[1], BODY_Y + Inches(0.1), w, "WHAT HAPPENED LIVE", color=TEXT_MUTE, size=SZ_EYEBROW,
          align=PP_ALIGN.LEFT, bold=True)
    bullets(s, xs[1], BODY_Y + Inches(0.5), w, [
        "The model took \"Please try again\" literally and called the dead API twice.",
        "Against a flaky service, that's a retry loop you pay for.",
        "Fix 1: catch errors inside your tool and return what to do next.",
        "Fix 2: pass failure_error_function= to control the message.",
    ], accent=CORAL, size=SZ_BODY_SM, step=Inches(0.66))
    band(s, BODY_Y + Inches(3.55), "Week 10's lesson, unchanged: the agent reads your error message. Write it on purpose.",
         accent=CORAL)
    notes(s, """
ERRORS (4 min). This is a real behaviour we saw while building the notebook: with the
default error message, the model retried a dead tool. Run the cell and count the calls.
""")


def s16_mcp(deck):
    s = deck.slide()
    title(s, "MCP in one line", eyebrow_text="Part 8", accent=MINT)
    xs, w = cols(2, gap=Inches(0.44))
    label(s, xs[0], BODY_Y + Inches(0.02), w, "WEEK 10 — YOU WROTE THE BRIDGE", color=CORAL,
          size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    code_block(s, xs[0], BODY_Y + Inches(0.32), w, Inches(2.6), [
        "listed = (await s.list_tools()).tools",
        "TOOLS  = to_openai(listed)",
        "...",
        "for call in reply.tool_calls:",
        "    res = await s.call_tool(",
        "        call.function.name, args)",
        "    messages.append(tool_msg(res))",
    ], size=Pt(10.5))
    label(s, xs[1], BODY_Y + Inches(0.02), w, "WEEK 11 — THE SDK DOES IT", color=MINT,
          size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    code_block(s, xs[1], BODY_Y + Inches(0.32), w, Inches(2.6), [
        "async with MCPServerStdio(",
        '    params={"command": sys.executable,',
        '            "args": ["travel_mcp_server.py"]},',
        ") as travel_facts:",
        "",
        "    agent = Agent(...,",
        "        mcp_servers=[travel_facts])",
    ], size=Pt(10.5))
    band(s, BODY_Y + Inches(3.2), "Same FastMCP server as last week. Function tools and MCP tools sit side by side; "
                                  "remote servers use MCPServerStreamableHttp.", accent=MINT, h=Inches(0.8))
    notes(s, """
MCP (6 min). The notebook writes a small FastMCP server with %%writefile, so it works in
Colab too. Then one argument connects it.

If anyone installs mcp themselves: pin mcp<2. mcp 2.x removed mcp.server.fastmcp
(FastMCP was renamed to MCPServer). requirements.txt already pins it.
""")


# ------------------------------------------------------------------ memory, context, tracing

def s17_div_memory(deck):
    s = divider(deck, "04", "Hands-on 3 · 25 minutes", "Memory, context and tracing",
                "Sessions remember. Context stays hidden. Traces show you everything.", accent=AMBER)
    notes(s, "TRANSITION. After the break. Notebook Parts 9–11.")


def s18_sessions(deck):
    s = deck.slide()
    title(s, "Sessions: your Conversation class, packaged", eyebrow_text="Part 9", accent=AMBER)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.1), w, Inches(2.4), [
        "from agents import SQLiteSession",
        "",
        'trip = SQLiteSession("asha-goa-trip")',
        "",
        "await Runner.run(concierge,",
        '    "Flights BLR to Goa, 2 Oct?", session=trip)',
        "await Runner.run(concierge,",
        '    "Which of those is in the afternoon?", session=trip)',
    ], size=Pt(10.5))
    label(s, xs[1], BODY_Y + Inches(0.1), w, "WHAT TO KNOW", color=TEXT_MUTE, size=SZ_EYEBROW,
          align=PP_ALIGN.LEFT, bold=True)
    bullets(s, xs[1], BODY_Y + Inches(0.5), w, [
        "\"Which of those\" only works because the session replays history.",
        "Add a path — SQLiteSession(\"id\", \"trips.db\") — and it survives restarts.",
        "Redis, SQLAlchemy and OpenAI-hosted sessions exist too.",
        "Every stored item is re-sent every turn: Week 10's context budget.",
    ], accent=AMBER, size=SZ_BODY_SM, step=Inches(0.66))
    band(s, BODY_Y + Inches(3.2), "OpenAIResponsesCompactionSession = Week 10's summarise-and-drop, as a drop-in.",
         accent=AMBER)
    notes(s, "SESSIONS (7 min). Run the four-turn conversation, then the fresh session that knows nothing.")


def s19_context(deck):
    s = deck.slide()
    title(s, "Context is for your code, not the model", eyebrow_text="Part 10", accent=AMBER)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.1), w, Inches(2.9), [
        "@dataclass",
        "class Traveller:",
        "    name: str",
        "    budget_per_night_inr: int",
        "    loyalty_id: str      # sensitive",
        "",
        "@function_tool",
        "def my_profile(ctx: RunContextWrapper[Traveller]):",
        "    return f\"{ctx.context.name} ...\"",
        "",
        "Runner.run(agent, q, context=asha)",
    ], size=Pt(10.5))
    bx = xs[1]
    diag_box(s, bx, BODY_Y + Inches(0.2), w, Inches(0.7), "context  (Traveller object)", accent=AMBER,
             fill=PANEL_HI, size=Pt(12))
    bw = Inches(1.85)
    diag_box(s, bx, BODY_Y + Inches(1.35), bw, Inches(0.7), "your tools", accent=MINT, size=Pt(12))
    diag_box(s, bx + w - bw, BODY_Y + Inches(1.35), bw, Inches(0.7), "the model",
             accent=CORAL, size=Pt(12))
    arrow(s, bx + bw // 2, BODY_Y + Inches(0.9), bx + bw // 2, BODY_Y + Inches(1.35), color=MINT)
    label(s, bx + w - bw, BODY_Y + Inches(0.98), bw, "never sees it", color=CORAL,
          size=Pt(11), bold=True)
    arrow(s, bx + bw, BODY_Y + Inches(1.7), bx + w - bw, BODY_Y + Inches(1.7), color=STROKE_HI)
    label(s, bx + bw, BODY_Y + Inches(1.42), w - 2 * bw, "only what tools return", color=TEXT_MUTE,
          size=Pt(10))
    rect(s, bx, BODY_Y + Inches(2.3), w, Inches(0.7), fill=BG_DEEP, line=STROKE_HI)
    _, tf = textbox(s, bx + Inches(0.24), BODY_Y + Inches(2.44), w - Inches(0.48), Inches(0.5))
    write(tf, "Live check: loyalty id in prompt → False. In conversation → False.",
          size=SZ_BODY_SM, color=TEXT, font=FONT_MONO, space_after=0)
    band(s, BODY_Y + Inches(3.3), "User ids, auth tokens, DB connections: inject them as context. "
                                  "Never ask the model to carry them.", accent=AMBER)
    notes(s, """
CONTEXT (7 min). This is the concept people most often get wrong. Context is dependency
injection: a Python object handed to your tools and instruction functions. It is not sent
to the model. The notebook proves it by searching everything the model was sent.

Security framing: if the model has to pass the user id back to a tool, a prompt injection
can change it. If the tool reads it from context, it can't.
""")


def s20_tracing(deck):
    s = deck.slide()
    title(s, "Tracing: every run, recorded", eyebrow_text="Part 11", accent=CORAL)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.1), w, Inches(1.6), [
        'with trace("Asha plans Goa"):',
        "    await Runner.run(agent, turn1, ...)",
        "    await Runner.run(agent, turn2, ...)",
        "# -> platform.openai.com/traces",
    ], size=Pt(11))
    code_block(s, xs[0], BODY_Y + Inches(1.9), w, Inches(1.8), [
        "class PrintSpans(TracingProcessor):",
        "    def on_span_end(self, span): ...",
        "",
        "add_trace_processor(PrintSpans())",
        "# your Week 10 trace(), as a plugin",
    ], size=Pt(11))
    label(s, xs[1], BODY_Y + Inches(0.1), w, "WHAT OUR PROCESSOR PRINTED", color=TEXT_MUTE,
          size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    code_block(s, xs[1], BODY_Y + Inches(0.4), w, Inches(3.3), [
        "┌─ trace: Asha checks Dubai",
        "│  Response                1515 ms",
        "│  Function my_profile        1 ms",
        "│  Response                1368 ms",
        "│  Function check_visa        1 ms",
        "│  Function search_flights    1 ms",
        "│  Response                1849 ms",
        "│  Agent    Personal Concierge 4741 ms",
        "└─ end",
    ], size=Pt(10.5))
    band(s, BODY_Y + Inches(3.95), "Tools took 1 ms. The model took 4.7 s. Now you know where to optimise.",
         accent=CORAL, h=Inches(0.6))
    notes(s, """
TRACING (6 min). Open the dashboard live. Then run the custom processor cell and read the
span timings: the tools are instant, the model calls are the whole latency. That changes
where you optimise — fewer turns, not faster functions.

Processors are how teams send traces to Langfuse, Datadog or their own logs.
""")


def s21_v1(deck):
    s = deck.slide()
    title(s, "Concierge v1: everything from today", eyebrow_text="Part 12", accent=VIOLET)
    cx = M_L + Inches(4.3)
    diag_box(s, cx, BODY_Y + Inches(0.1), Inches(3.3), Inches(0.9), "Travel Concierge v1\n(dynamic instructions)",
             accent=VIOLET, fill=PANEL_HI, size=Pt(12))
    parts = [("my_profile", "context", AMBER), ("search_flights", "function", MINT),
             ("search_hotels", "function", MINT), ("ask_visa_expert", "agent as tool", CYAN),
             ("WebSearchTool", "hosted", VIOLET), ("travel-facts", "MCP server", CORAL)]
    xs, w = cols(6, gap=Inches(0.14))
    for x, (name, kind, accent) in zip(xs, parts):
        diag_box(s, x, BODY_Y + Inches(1.75), w, Inches(0.78), f"{name}\n{kind}", accent=accent, size=Pt(10),
                 bold=False)
        arrow(s, cx + Inches(1.65), BODY_Y + Inches(1.0), x + w // 2, BODY_Y + Inches(1.75),
              color=STROKE_HI, pt=1)
    rect(s, M_L, BODY_Y + Inches(2.85), CONTENT_W, Inches(0.6), fill=PANEL, line=STROKE)
    _, tf = textbox(s, M_L + Inches(0.3), BODY_Y + Inches(2.98), CONTENT_W - Inches(0.6), Inches(0.4))
    write(tf, "+ SQLiteSession for memory  ·  Traveller context  ·  one trace  ·  max_turns=12",
          size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
    band(s, BODY_Y + Inches(3.7), "Live run: 7 model calls, a nested specialist loop, MCP and memory — in one question.",
         accent=VIOLET)
    notes(s, "PART 12 (5 min). Run it, open its trace, find the nested Visa Expert agent span.")


def s22_gaps(deck):
    s = deck.slide()
    title(s, "What v1 still can't do", eyebrow_text="Tomorrow", accent=CORAL)
    subtitle(s, "In the live run, it offered to book — although its rules say it can't. Instructions are requests.")
    xs, w = cols(4, gap=Inches(0.26))
    for x, (gap, fix, accent) in zip(xs, [
        ("It offered to book", "Human approval: needs_approval, pause, resume.", CORAL),
        ("It accepts a passport number", "Input guardrails that trip before the agent runs.", AMBER),
        ("It would write your essay", "A topic guardrail — which needs its own evals.", VIOLET),
        ("Every tool in one agent", "Specialist desks and handoffs.", MINT),
    ]):
        rect(s, x, BODY_Y + Inches(0.5), w, Inches(2.6), fill=PANEL, line=STROKE)
        b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, BODY_Y + Inches(0.5), w, Pt(3))
        _fill(b, accent); _line(b, None); b.shadow.inherit = False
        _, tf = textbox(s, x + Inches(0.24), BODY_Y + Inches(0.78), w - Inches(0.48), Inches(0.9))
        write(tf, gap, size=Pt(15), color=accent, bold=True, space_after=0)
        _, tf = textbox(s, x + Inches(0.24), BODY_Y + Inches(1.72), w - Inches(0.48), Inches(1.2))
        write(tf, fix, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
    band(s, BODY_Y + Inches(3.4), "…and tomorrow it gets a voice.", accent=VIOLET)
    notes(s, """
GAPS (3 min). End on the observed failure: it offered to book despite its rules. That's
the whole motivation for tomorrow — enforcement lives in code, not in the prompt.
""")


def s23_qna(deck):
    qna(deck, ["01_agents_sdk_foundations.ipynb has everything from today, plus five exercises.",
               "Before tomorrow: add one tool of your own, and break one docstring on purpose."],
        ["“Can I use Claude or Gemini with it?”", "“SDK or LangChain for my project?”",
         "“What does a run like this cost?”"], VIOLET)
