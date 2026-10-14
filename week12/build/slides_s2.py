"""Week 12 · Session 2 — agents with create_agent: the data analyst."""

from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

from theme import (AMBER, BG_DEEP, CORAL, CYAN, MINT, PANEL, PANEL_HI, STROKE, STROKE_HI, TEXT,
                   TEXT_DIM, TEXT_MUTE, VIOLET, BODY_Y, CONTENT_W, FONT_MONO, M_L, M_R, W,
                   SZ_BODY, SZ_BODY_SM, SZ_EYEBROW,
                   arrow, badge, card, code_block, cols, diag_box, label, rect, subtitle, table,
                   textbox, title, write, notes, _fill, _line)
from common import band, bullets, divider, qna, title_slide
from slides_s1 import agenda


def s18_title(deck):
    s = title_slide(deck, "Week 12  ·  Session 2 of 3", "Agents with create_agent",
                    "A data analyst that investigates — and when not to trust it",
                    ["Tools, memory, structured findings, charts — and middleware for everything else.",
                     "Notebook: 02_agents_create_agent.ipynb"], VIOLET)
    notes(s, "OPEN (2 min). Start from last session's closing question: why did Orbit's rating drop?")


def s19_agenda(deck):
    agenda(deck, "Two and a half hours", [
        ("0:00", "The question a pipeline can't answer", "10 min", "…and the map from Weeks 10 and 11", VIOLET),
        ("0:10", "Safe tools + create_agent", "30 min", "Schemas as guardrails; units and denominators", VIOLET),
        ("0:40", "Make it investigate", "20 min", "One call vs twelve: the prompt does it", MINT),
        ("1:00", "Streaming, structure, memory, charts", "25 min", "What a real analyst UI needs", CYAN),
        ("1:25", "Break", "15 min", "", TEXT_MUTE),
        ("1:40", "Middleware", "35 min", "Budgets, PII, approvals, tool errors, your own", AMBER),
        ("2:15", "Capstone + the worst bug", "15 min", "The model can't see its own chart", CORAL),
    ], VIOLET)


def s20_map(deck):
    s = deck.slide()
    title(s, "\"Why did Orbit's rating drop, and when?\"", eyebrow_text="Why an agent now", accent=VIOLET)
    subtitle(s, "You can't write the steps down: the next query depends on what the last one found.")
    y = table(s, M_L, BODY_Y + Inches(0.45), CONTENT_W,
              ["Week 10 · by hand", "Week 11 · Agents SDK", "Week 12 · LangChain"],
              [["while loop", "Runner.run", "create_agent(...).invoke"],
               ["TOOLS + DISPATCH", "@function_tool", "@tool"],
               ["messages list", "Session", "checkpointer + thread_id"],
               ["max_steps", "max_turns", "ModelCallLimitMiddleware"],
               ["gate on send_email", "needs_approval", "HumanInTheLoopMiddleware"],
               ["guardrails", "guardrails", "middleware"]],
              col_ratios=[1, 1, 1.2], row_h=Inches(0.46), accent=VIOLET, size=Pt(12))
    notes(s, "MAP (5 min). Same concepts, third vocabulary. Say it out loud so nobody thinks this is new.")


def s21_create_agent(deck):
    s = deck.slide()
    title(s, "create_agent: the loop, as a graph", eyebrow_text="Part 2", accent=VIOLET)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.1), w, Inches(2.6), [
        "analyst = create_agent(",
        '    "openai:gpt-4.1-mini",',
        "    tools=[describe_data, aggregate,",
        "           correlation, make_chart],",
        "    system_prompt=ANALYST_PROMPT,",
        ")",
        "r = analyst.invoke({\"messages\": [",
        '    {"role": "user", "content": q}]})',
    ], size=Pt(11))
    bx = xs[1] + Inches(0.4)
    for i, (t, acc) in enumerate([("__start__", STROKE_HI), ("model", VIOLET), ("tools", MINT), ("__end__", STROKE_HI)]):
        diag_box(s, bx, BODY_Y + Inches(0.1) + i * Inches(0.72), Inches(2.2), Inches(0.5), t, accent=acc, size=Pt(11))
    for i in range(3):
        arrow(s, bx + Inches(1.1), BODY_Y + Inches(0.6) + i * Inches(0.72), bx + Inches(1.1),
              BODY_Y + Inches(0.82) + i * Inches(0.72), color=STROKE_HI)
    label(s, bx + Inches(2.3), BODY_Y + Inches(1.35), Inches(2.4), "tools → model\nuntil no tool call",
          color=CORAL, size=Pt(10), align=PP_ALIGN.LEFT, h=Inches(0.5))
    band(s, BODY_Y + Inches(3.0), "Input and output are state — a dict with a messages list. Your Week 10 list, inside a graph.",
         accent=VIOLET)
    notes(s, "CREATE_AGENT (8 min). print(list(analyst.get_graph().nodes)) shows the four nodes. Next week they draw their own.")


def s22_safe_tools(deck):
    s = deck.slide()
    title(s, "The schema is a guardrail", eyebrow_text="Part 1 · safe tools", accent=VIOLET)
    xs, w = cols(2, gap=Inches(0.5))
    for x, (head, body, accent) in zip(xs, [
        ("\"Run any pandas code\" (pandas agent)", ["The model writes Python; you execute it on your machine.",
                                                    "Rung 5 of Week 10's ladder: arbitrary code execution.",
                                                    "Lives in langchain_experimental for a reason."], CORAL),
        ("A few tools with Literal schemas", ["metric: Literal[\"revenue_inr\", \"avg_rating\", ...]",
                                             "The model can't ask for a column that doesn't exist.",
                                             "Live: it asked for metric=\"rating\"; the schema rejected it and it corrected itself."], MINT),
    ]):
        rect(s, x, BODY_Y + Inches(0.2), w, Inches(2.9), fill=PANEL, line=accent)
        label(s, x + Inches(0.3), BODY_Y + Inches(0.42), w - Inches(0.6), head, color=accent, size=Pt(15),
              align=PP_ALIGN.LEFT, bold=True, h=Inches(0.4))
        bullets(s, x + Inches(0.34), BODY_Y + Inches(1.0), w - Inches(0.6), body, accent=accent,
                size=SZ_BODY_SM, step=Inches(0.62))
    band(s, BODY_Y + Inches(3.35), "Constrain what the model can ask for, and a whole class of errors can't happen.", accent=VIOLET)
    notes(s, "SAFE TOOLS (7 min).")


def s23_units(deck):
    s = deck.slide()
    title(s, "Units and denominators, or it guesses", eyebrow_text="What went wrong first",
          accent=CORAL)
    badge(s, W - M_R - Inches(1.6), Inches(0.66), "photograph this", color=CORAL)
    xs, w = cols(2, gap=Inches(0.5))
    for x, (head, bad, fix) in zip(xs, [
        ("No units", "INR revenue reported as \"$255,336\". The tool returned bare numbers; the model assumed dollars.",
         "Label every output: INR, %, days."),
        ("No denominator", "\"Guwahati: 60% of Orbit orders returned in March\" — high confidence, from about 5 orders.",
         "Return n_orders per group; forbid conclusions from < 20."),
    ]):
        rect(s, x, BODY_Y + Inches(0.2), w, Inches(3.0), fill=PANEL, line=CORAL)
        label(s, x + Inches(0.3), BODY_Y + Inches(0.42), w - Inches(0.6), head, color=CORAL, size=Pt(18),
              align=PP_ALIGN.LEFT, bold=True, h=Inches(0.4))
        _, tf = textbox(s, x + Inches(0.3), BODY_Y + Inches(1.0), w - Inches(0.6), Inches(1.3))
        write(tf, bad, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
        _, tf = textbox(s, x + Inches(0.3), BODY_Y + Inches(2.4), w - Inches(0.6), Inches(0.7))
        write(tf, "→ " + fix, size=SZ_BODY_SM, color=MINT, bold=True, space_after=0)
    band(s, BODY_Y + Inches(3.45), "After the fix, live: \"Guwahati — 8.1 days over 138 orders.\" It cites the denominator.",
         accent=MINT)
    notes(s, "UNITS (5 min). Both happened while building the notebook. The model guesses whatever the tool doesn't say.")


def s24_investigate(deck):
    s = deck.slide()
    title(s, "One call vs twelve: the prompt does it", eyebrow_text="Part 2 · make it investigate", accent=MINT)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.1), w, Inches(1.6), [
        'system_prompt="You are a data analyst.',
        '  Use tools for every number."',
        "",
        "-> 1 tool call. Finds WHEN (March).",
        "-> \"we should look into factors...\"",
    ], size=Pt(11))
    code_block(s, xs[1], BODY_Y + Inches(0.1), w, Inches(1.6), [
        "DATA · INVESTIGATION POLICY ·",
        "STOPPING CONDITION · OUTPUT",
        "",
        "-> 12 tool calls: returns, delivery,",
        "   discounts, channels, cities",
    ], size=Pt(11))
    rect(s, M_L, BODY_Y + Inches(1.95), CONTENT_W, Inches(1.3), fill=PANEL, line=AMBER)
    _, tf = textbox(s, M_L + Inches(0.3), BODY_Y + Inches(2.12), CONTENT_W - Inches(0.6), Inches(1.0))
    write(tf, [("Why the DATA block exists", {"bold": True, "color": AMBER}),
               ("Without it the agent asked for month \"2023-01\" — it guessed the year from its training — got "
                "\"no orders\", and in the capstone spiralled into the call limit before answering anything.",
                {"color": TEXT_DIM})], size=SZ_BODY_SM, space_after=Pt(5))
    band(s, BODY_Y + Inches(3.5), "Same model, same tools. Week 10's six prompt blocks are still the highest-return fix.",
         accent=MINT, h=Inches(0.6))
    notes(s, "INVESTIGATE (15 min). Run both cells. Count the tool calls out loud.")


def s25_memory(deck):
    s = deck.slide()
    title(s, "Streaming, structure and memory", eyebrow_text="Parts 3–6", accent=CYAN)
    xs, w = cols(3, gap=Inches(0.3))
    for x, (head, code, note, accent) in zip(xs, [
        ("Streaming", ['for step in agent.stream(q,', '    stream_mode="updates"):', "    ..."],
         "One event per step: the live \"thinking…\" UI.", CYAN),
        ("Structured findings", ["create_agent(...,", "    response_format=Finding)", 'r["structured_response"]'],
         "headline, evidence, ruled_out, confidence — for a dashboard.", VIOLET),
        ("Memory", ["create_agent(...,", "    checkpointer=InMemorySaver())", '{"thread_id": "priya-monday"}'],
         "\"Now just for Mumbai\" works. A new thread_id starts fresh.", MINT),
    ]):
        label(s, x, BODY_Y + Inches(0.1), w, head.upper(), color=accent, size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
        code_block(s, x, BODY_Y + Inches(0.42), w, Inches(1.4), code, size=Pt(10))
        _, tf = textbox(s, x, BODY_Y + Inches(2.0), w, Inches(0.9))
        write(tf, note, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
    band(s, BODY_Y + Inches(3.1), "The checkpointer saves the whole graph state — that's what lets a run pause for a human.",
         accent=CYAN)
    notes(s, "PARTS 3–6 (25 min). Swap InMemorySaver for SqliteSaver/PostgresSaver for real persistence.")


def s26_div_mw(deck):
    s = divider(deck, "03", "Middleware · 35 minutes", "Where the guardrails live now",
                "Hooks before and after the model, and around every tool call.", accent=AMBER)
    notes(s, "TRANSITION. Notebook Part 7.")


def s27_mw_map(deck):
    s = deck.slide()
    title(s, "Middleware, mapped", eyebrow_text="Part 7", accent=AMBER)
    y = table(s, M_L, BODY_Y + Inches(0.05), CONTENT_W,
              ["Middleware", "Does", "Week 10/11 equivalent"],
              [["ModelCallLimitMiddleware / ToolCallLimitMiddleware", "budgets", "max_steps / max_turns"],
               ["SummarizationMiddleware", "compacts old turns", "summarise-and-drop"],
               ["PIIMiddleware", "redact / mask / hash / block", "input guardrail"],
               ["HumanInTheLoopMiddleware", "pause: approve, edit, reject", "needs_approval"],
               ["ToolErrorMiddleware", "what the model is told on failure", "failure_error_function"],
               ["@before_model · @dynamic_prompt · …", "your own hooks", "your own guardrails"]],
              col_ratios=[1.6, 1.2, 1.1], row_h=Inches(0.52), accent=AMBER, size=Pt(12))
    band(s, y + Inches(0.2), "Middleware is a list you attach. Order matters: they run in sequence around each step.", accent=AMBER)
    notes(s, "MAP (4 min).")


def s28_budgets(deck):
    s = deck.slide()
    title(s, "A model-call limit is not a cost cap", eyebrow_text="7a · budgets, measured", accent=AMBER)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.1), w, Inches(2.3), [
        "middleware=[",
        "  ModelCallLimitMiddleware(run_limit=3,",
        '                           exit_behavior="end"),',
        '  ToolCallLimitMiddleware(tool_name="make_chart",',
        "                          run_limit=1)]",
    ], size=Pt(10.5))
    code_block(s, xs[1], BODY_Y + Inches(0.1), w, Inches(2.3), [
        "model calls        : 3",
        "tool calls executed: 20",
        "tool calls blocked : 17",
        "",
        "# one model call asked for",
        "# twenty tools in parallel",
    ], size=Pt(11))
    band(s, BODY_Y + Inches(2.7), "The chart limit worked. But 3 model calls still ran 20 tools. Cap the tools that cost money too.",
         accent=AMBER, h=Inches(0.8))
    notes(s, "BUDGETS (6 min). Real numbers from the notebook run.")


def s29_pii(deck):
    s = deck.slide()
    title(s, "Every safety layer worked. The task failed.", eyebrow_text="7b · PII redaction", accent=CORAL)
    badge(s, W - M_R - Inches(1.6), Inches(0.66), "photograph this", color=CORAL)
    code_block(s, M_L, BODY_Y + Inches(0.05), CONTENT_W, Inches(1.5), [
        "what the model saw: ...email a short summary to [REDACTED_EMAIL]",
        "approval screen   : send_report -> [REDACTED_EMAIL]",
        "actually sent to  : [REDACTED_EMAIL]          # and a human approved it",
    ], size=Pt(11.5))
    xs, w = cols(2, gap=Inches(0.5))
    card(s, xs[0], BODY_Y + Inches(1.8), w, Inches(1.6), "Why",
         ["Redaction removed data the task needed.",
          "The approval screen showed a placeholder — nothing real to check."],
         accent=CORAL, body_size=SZ_BODY_SM, pad=Inches(0.24))
    card(s, xs[1], BODY_Y + Inches(1.8), w, Inches(1.6), "Fix: design, not a setting",
         ["The user says \"email Priya\". A tool looks her up in a directory, in code.",
          "The address never enters the chat. The approver sees \"Priya\"."],
         accent=MINT, body_size=SZ_BODY_SM, pad=Inches(0.24))
    band(s, BODY_Y + Inches(3.65), "Keep PII out of the conversation. Don't just scrub it once it's there.", accent=CORAL, h=Inches(0.6))
    notes(s, "PII (8 min). Deterministic: redaction is regex-based, so this reproduces every time. Run it.")


def s30_hitl(deck):
    s = deck.slide()
    title(s, "Approve, edit or reject", eyebrow_text="7c · HumanInTheLoopMiddleware", accent=CORAL)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.1), w, Inches(2.9), [
        "HumanInTheLoopMiddleware(",
        '    interrupt_on={"email_colleague": True})',
        "",
        "r = agent.invoke(q, cfg)",
        'r["__interrupt__"]   # the paused call',
        "",
        "agent.invoke(Command(resume={\"decisions\": [",
        '  {"type": "edit", "edited_action": {...}}]}),',
        "  cfg)",
    ], size=Pt(10.5))
    bullets(s, xs[1], BODY_Y + Inches(0.3), w, [
        "approve — run it as proposed.",
        "edit — a human fixes the args first. Live: a new subject line went out.",
        "reject — with a reason the model reads.",
        "Needs a checkpointer: the paused state is saved, so the decision can come a day later.",
    ], accent=CORAL, size=SZ_BODY_SM, step=Inches(0.72))
    notes(s, "HITL (8 min). Edit is the one the SDK doesn't have natively — worth showing.")


def s31_errors(deck):
    s = deck.slide()
    title(s, "When a tool throws: opposite defaults", eyebrow_text="7e · tool errors", accent=AMBER)
    y = table(s, M_L, BODY_Y + Inches(0.05), CONTENT_W,
              ["", "Agents SDK (Week 11)", "LangChain v1"],
              [["A tool raises", "the model is told the error text", "the run halts"],
               ["Risk", "internal hosts and tokens reach the model; retry loops", "one flaky API kills the conversation"],
               ["You control it with", "failure_error_function", "ToolErrorMiddleware(on_error=...)"]],
              col_ratios=[0.8, 1.5, 1.4], row_h=Inches(0.6), accent=AMBER, size=Pt(12))
    code_block(s, M_L, y + Inches(0.25), CONTENT_W, Inches(1.2), [
        "raise ConnectionError(\"inventory-api.internal:8443 timed out (auth=svc-token-9f2c)\")",
        "With ToolErrorMiddleware: \"...the live stock service is unavailable. Please try again later.\"",
        "Leaked the internal host or token to the model? False",
    ], size=Pt(10.5))
    notes(s, "ERRORS (5 min). We found this by accident — a chart bug crashed a whole run.")


def s32_chart_bug(deck):
    s = deck.slide()
    title(s, "The model can't see the chart it made", eyebrow_text="The worst bug we hit", accent=CORAL)
    badge(s, W - M_R - Inches(1.6), Inches(0.66), "photograph this", color=CORAL)
    xs, w = cols(2, gap=Inches(0.5))
    label(s, xs[0], BODY_Y + Inches(0.02), w, "EMAILED TO THE PRODUCT TEAM — AND APPROVED", color=CORAL,
          size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    rect(s, xs[0], BODY_Y + Inches(0.32), w, Inches(1.3), fill=BG_DEEP, line=CORAL)
    _, tf = textbox(s, xs[0] + Inches(0.26), BODY_Y + Inches(0.48), w - Inches(0.52), Inches(1.1))
    write(tf, "\"…showing stable ratings around 3.9 stars and no dramatic spikes in return rates.\"",
          size=SZ_BODY_SM, color=CORAL, italic=True, space_after=0)
    label(s, xs[1], BODY_Y + Inches(0.02), w, "THE TRUTH", color=MINT, size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    rect(s, xs[1], BODY_Y + Inches(0.32), w, Inches(1.3), fill=BG_DEEP, line=MINT)
    _, tf = textbox(s, xs[1] + Inches(0.26), BODY_Y + Inches(0.48), w - Inches(0.52), Inches(1.1))
    write(tf, "March: rating 2.98, returns 14.8%. The biggest story in the data.",
          size=SZ_BODY_SM, color=MINT, space_after=0)
    card(s, xs[0], BODY_Y + Inches(1.9), w, Inches(1.5), "Why",
         ["make_chart returned only a file path. The model described a PNG it never saw, "
          "using the H1 average from memory."], accent=CORAL, body_size=SZ_BODY_SM, pad=Inches(0.24))
    card(s, xs[1], BODY_Y + Inches(1.9), w, Inches(1.5), "Fix",
         ["The tool returns the plotted numbers too.",
          "The approval screen shows the email body, not just the subject."], accent=MINT,
         body_size=SZ_BODY_SM, pad=Inches(0.24))
    band(s, BODY_Y + Inches(3.65), "Tools that make things for humans must also tell the model what's in them.",
         accent=CORAL, h=Inches(0.6))
    notes(s, """
WORST BUG (6 min). End the session on this. Every individual part worked: the tool made a
correct chart, memory worked, the approval step ran. The model still sent a confident,
wrong report, because it was describing something it couldn't see, and the human approved
a subject line instead of the content.
""")


def s33_qna(deck):
    qna(deck, ["02_agents_create_agent.ipynb — try the five exercises, especially 'break the schema guardrail'.",
               "Next session: agentic RAG, and MCP servers through LangChain."],
        ["“Pandas agent or safe tools?”", "“How do I test an agent like this?”",
         "“Where does the checkpointer store things?”"], VIOLET)
