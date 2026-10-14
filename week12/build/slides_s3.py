"""Week 12 · Session 3 — agentic RAG + MCP."""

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


def s34_title(deck):
    s = title_slide(deck, "Week 12  ·  Session 3 of 3", "Agentic RAG + MCP",
                    "Documents, data and the web — and the agent picks",
                    ["The analyst finally finds the root cause of Orbit's March.",
                     "Notebook: 03_agentic_rag_mcp.ipynb"], MINT)
    notes(s, "OPEN (2 min). Last session ended with 'the data can't show the root cause'. Today it gets the release notes.")


def s35_agenda(deck):
    agenda(deck, "Two and a half hours", [
        ("0:00", "Classic RAG, the v1 way", "20 min", "retriever | prompt | llm — and where it stops", MINT),
        ("0:20", "Knowledge sources as tools", "30 min", "Docs with scores, read-only SQL, the web", MINT),
        ("0:50", "Routing and multi-step", "25 min", "Four questions, four patterns; the firmware payoff", CYAN),
        ("1:15", "Break", "15 min", "", TEXT_MUTE),
        ("1:30", "Check the trajectory", "20 min", "Parallel calls that guess, and the fix", CORAL),
        ("1:50", "Measure routing", "10 min", "A six-question eval", AMBER),
        ("2:00", "MCP through LangChain", "30 min", "Two servers, least privilege, the incident brief", VIOLET),
    ], MINT)


def s36_three_sources(deck):
    s = deck.slide()
    title(s, "Three kinds of knowledge, one agent", eyebrow_text="The setup", accent=MINT)
    y = table(s, M_L, BODY_Y + Inches(0.05), CONTENT_W,
              ["Source", "What's in it", "Tool", "Guardrail"],
              [["Documents", "policies, manuals, firmware release notes", "search_docs (vector search + scores)", "scores tell it when to re-search"],
               ["Data", "six months of sales", "query_sales (text-to-SQL)", "a read-only database connection"],
               ["The web", "public, current information", "web_search (Tavily)", "\"NOT for Nimbus's own products\""]],
              col_ratios=[0.7, 1.2, 1.3, 1.3], row_h=Inches(0.62), accent=MINT, size=Pt(12))
    band(s, y + Inches(0.25), "Agentic RAG: retrieval becomes a tool the agent picks, repeats and combines.",
         accent=MINT, h=Inches(0.7))
    notes(s, "SETUP (4 min). All Nimbus documents are fictional and short enough to read on screen.")


def s37_classic(deck):
    s = deck.slide()
    title(s, "Classic RAG answers one kind of question", eyebrow_text="Part 2", accent=MINT)
    code_block(s, M_L, BODY_Y + Inches(0.05), CONTENT_W, Inches(1.2), [
        'classic_rag = ({"context": retriever | format_docs, "question": RunnablePassthrough()}',
        "               | rag_prompt | llm | StrOutputParser())          # replaces RetrievalQA",
    ], size=Pt(11.5))
    xs, w = cols(2, gap=Inches(0.5))
    card(s, xs[0], BODY_Y + Inches(1.5), w, Inches(1.8), "Asked about the warranty",
         ["Retrieves the policy, answers correctly, cites [warranty-policy]."], accent=MINT,
         body_size=SZ_BODY_SM, pad=Inches(0.24))
    card(s, xs[1], BODY_Y + Inches(1.5), w, Inches(1.8), "Asked if firmware 2.3 hurt ratings",
         ["\"The context does not provide any information about… average ratings.\"",
          "The ratings are in a database. It can't notice it needs another source."], accent=CORAL,
         body_size=SZ_BODY_SM, pad=Inches(0.24))
    band(s, BODY_Y + Inches(3.6), "Classic RAG always does exactly one thing: retrieve, then answer.", accent=MINT, h=Inches(0.6))
    notes(s, "CLASSIC (10 min). Real output. The second answer is honest — and useless.")


def s38_sql(deck):
    s = deck.slide()
    title(s, "The guardrail belongs at the layer that enforces it", eyebrow_text="Part 3 · text-to-SQL",
          accent=AMBER)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.1), w, Inches(2.3), [
        "# the real guardrail:",
        'sqlite3.connect("file:sales.db?mode=ro",',
        "                uri=True)",
        "",
        'query_sales("DELETE FROM orders")',
    ], size=Pt(11))
    rect(s, xs[1], BODY_Y + Inches(0.1), w, Inches(2.3), fill=BG_DEEP, line=MINT)
    _, tf = textbox(s, xs[1] + Inches(0.26), BODY_Y + Inches(0.3), w - Inches(0.52), Inches(2.0))
    write(tf, [("SQL error: attempt to write a readonly database", {"font": FONT_MONO, "color": MINT, "size": Pt(11)}),
               ("The model can write any SQL it likes. The connection can't change anything.",
                {"color": TEXT_DIM, "size": SZ_BODY_SM})], space_after=Pt(12))
    band(s, BODY_Y + Inches(2.7), "A regex that checks for SELECT is not a guardrail. A read-only connection is.",
         accent=AMBER, h=Inches(0.7))
    notes(s, "SQL (6 min). Run the DELETE live. Same idea as Week 10's scoped credentials.")


def s39_routing(deck):
    s = deck.slide()
    title(s, "Four questions, four decisions", eyebrow_text="Part 4 · routing, live", accent=CYAN)
    y = table(s, M_L, BODY_Y + Inches(0.05), CONTENT_W,
              ["Question", "Sources it chose", "Answer (short)"],
              [["Return policy if my Echo Bar arrives damaged?", "search_docs", "7 days, free courier pickup"],
               ["Orbit's return rate in March 2026?", "query_sales", "14.8% (16 of 108 orders)"],
               ["Latest Bluetooth version in budget earbuds?", "web_search", "5.4, with LE Audio"],
               ["Nimbus's Q4 2026 revenue target?", "search_docs", "not in any source — says so"]],
              col_ratios=[1.6, 0.9, 1.2], row_h=Inches(0.56), accent=CYAN, size=Pt(12))
    band(s, y + Inches(0.2), "It routes by reading tool descriptions. Routing quality is description quality.", accent=CYAN)
    notes(s, "ROUTING (8 min). The last row is the one classic RAG handles worst — it always retrieves something.")


def s40_payoff(deck):
    s = deck.slide()
    title(s, "The firmware question, answered", eyebrow_text="Part 4 · multi-step", accent=CYAN)
    subtitle(s, "Docs give the dates. Data gives the numbers. Neither could answer alone.")
    y = table(s, M_L, BODY_Y + Inches(0.5), CONTENT_W,
              ["Window (from the release notes)", "Orders (n)", "Avg rating", "Return rate"],
              [["before 2.3 — before 5 Mar", "233", "4.18", "5.2%"],
               ["2.3 live — 5 Mar to 9 Apr", "122", "2.70", "16.4%"],
               ["after 2.3.1 — from 10 Apr", "323", "4.22", "3.4%"]],
              col_ratios=[1.6, 0.6, 0.6, 0.6], row_h=Inches(0.56), accent=CYAN, size=Pt(13))
    band(s, y + Inches(0.25), "What broke [orbit-fw-2.3]: overheating while charging, and the app logged users out.",
         accent=CYAN, h=Inches(0.7))
    notes(s, "PAYOFF (8 min). The answer to the question Session 1 ended on. Real numbers from the capstone brief.")


def s41_parallel(deck):
    s = deck.slide()
    title(s, "Step B can't use step A's answer", eyebrow_text="Part 4 · parallel calls in the trajectory",
          accent=CORAL)
    badge(s, W - M_R - Inches(1.6), Inches(0.66), "photograph this", color=CORAL)
    xs, w = cols(2, gap=Inches(0.5))
    label(s, xs[0], BODY_Y + Inches(0.02), w, "PARALLEL CALLS ON (DEFAULT)", color=CORAL, size=SZ_EYEBROW,
          align=PP_ALIGN.LEFT, bold=True)
    code_block(s, xs[0], BODY_Y + Inches(0.32), w, Inches(1.9), [
        "step 1: [search_docs, search_docs,",
        "         search_docs, query_sales]",
        "SQL used:  2026-03-15, 2026-04-20",
        "MISMATCH — the answer still said '5 March'",
    ], size=Pt(11))
    label(s, xs[1], BODY_Y + Inches(0.02), w, "parallel_tool_calls=False", color=MINT, size=SZ_EYEBROW,
          align=PP_ALIGN.LEFT, bold=True)
    code_block(s, xs[1], BODY_Y + Inches(0.32), w, Inches(1.9), [
        "step 1: [search_docs]",
        "step 2: [query_sales]",
        "SQL used:  2026-03-05, 2026-04-10",
        "OK — matches the release notes",
    ], size=Pt(11))
    rect(s, M_L, BODY_Y + Inches(2.45), CONTENT_W, Inches(1.0), fill=PANEL, line=STROKE)
    _, tf = textbox(s, M_L + Inches(0.3), BODY_Y + Inches(2.6), CONTENT_W - Inches(0.6), Inches(0.8))
    write(tf, "The SQL was written in the same step as the document search, before the dates came back, so it "
              "guessed them. In our tests: 3 of 7 correct with parallel calls, every run correct without. Same prompt, same tools.",
          size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
    band(s, BODY_Y + Inches(3.7), "Keep parallel calls for independent work. Turn them off when step B needs step A's answer.",
         accent=CORAL, h=Inches(0.6))
    notes(s, """
PARALLEL (12 min) — the headline lesson of the session. The failing answers were fluent and
cited the right document, and described the wrong numbers. Only the trajectory shows it.

check_windows in the notebook is a dozen lines, and it's how we found the cause. A check
you run on every answer beats an instruction the model follows most of the time.

Week 11 celebrated parallel calls ("flights, hotel and visa at once"). Both are true: it
depends on whether the calls depend on each other.
""")


def s42_eval(deck):
    s = deck.slide()
    title(s, "Measure routing, don't eyeball it", eyebrow_text="Part 5", accent=AMBER)
    code_block(s, M_L, BODY_Y + Inches(0.05), CONTENT_W, Inches(2.7), [
        "question                                           expected                    correct",
        "Is liquid damage covered by the warranty?           [search_docs]               True",
        "How many Pulse X1 orders came from Pune?            [query_sales]               True",
        "What does firmware 2.3.1 fix on the Orbit?          [search_docs]               True",
        "Why is delivery to Guwahati slow, and how slow?     [query_sales, search_docs]  True",
        "Which channel gives the highest average discount?   [query_sales]               True",
        "What IP rating does the Echo Bar have?              [search_docs]               True",
        "",
        "routing accuracy: 100%",
    ], size=Pt(10.5))
    band(s, BODY_Y + Inches(3.0), "Change a tool description, rerun the eval. Week 10's trajectory evaluation, applied to routing.",
         accent=AMBER)
    notes(s, "EVAL (8 min). Exercise 1 breaks a description on purpose — watch the accuracy move.")


def s43_div_mcp(deck):
    s = divider(deck, "04", "MCP through LangChain · 30 minutes", "Two servers, one agent",
                "langchain-mcp-adapters turns any MCP server's tools into LangChain tools.", accent=VIOLET)
    notes(s, "TRANSITION. Notebook Part 6.")


def s44_mcp(deck):
    s = deck.slide()
    title(s, "MultiServerMCPClient", eyebrow_text="Part 6", accent=VIOLET)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.1), w, Inches(3.0), [
        "client = MultiServerMCPClient({",
        '  "support": {"command": "python",',
        '     "args": ["nimbus_support_server.py"],',
        '     "transport": "stdio"},',
        '  "files": {"command": "npx", "args": [',
        '     "-y", "@modelcontextprotocol/server-filesystem",',
        "     str(REPORTS)], \"transport\": \"stdio\"}})",
        "tools = await client.get_tools()     # 15 tools",
    ], size=Pt(10.5))
    label(s, xs[1], BODY_Y + Inches(0.1), w, "WHAT WE LEARNED WIRING IT UP", color=TEXT_MUTE, size=SZ_EYEBROW,
          align=PP_ALIGN.LEFT, bold=True)
    bullets(s, xs[1], BODY_Y + Inches(0.45), w, [
        "Least privilege: the filesystem server brings 14 tools, including move_file. We kept 3.",
        "MCP tools are async: await agent.ainvoke(). Plain invoke fails.",
        "The model doesn't know the server's root: it wrote to reports/reports/. Give it the absolute path.",
        "The same FastMCP you wrote in Week 10, unchanged.",
    ], accent=VIOLET, size=SZ_BODY_SM, step=Inches(0.72))
    notes(s, "MCP (12 min). If learners lack Node, the notebook skips the filesystem server gracefully.")


def s45_capstone(deck):
    s = deck.slide()
    title(s, "The incident brief: four sources, one file", eyebrow_text="Part 7 · capstone", accent=VIOLET)
    stages = [("search_docs", "release notes,\nsafety bulletin", MINT), ("query_sales", "3 windows,\nwith n", CYAN),
              ("list_tickets", "MCP: support\ndesk", VIOLET), ("search_docs", "4-hour escalation\nrule", MINT),
              ("write_file", "MCP: filesystem", VIOLET)]
    xs, w = cols(5, gap=Inches(0.3))
    for i, (x, (t, sub, acc)) in enumerate(zip(xs, stages)):
        diag_box(s, x, BODY_Y + Inches(0.3), w, Inches(1.1), f"{t}\n{sub}", accent=acc, size=Pt(10.5))
        if i < 4:
            arrow(s, x + w, BODY_Y + Inches(0.85), x + w + Inches(0.3), BODY_Y + Inches(0.85), color=STROKE_HI)
    rect(s, M_L, BODY_Y + Inches(1.75), CONTENT_W, Inches(1.4), fill=PANEL_HI, line=CORAL)
    _, tf = textbox(s, M_L + Inches(0.3), BODY_Y + Inches(1.92), CONTENT_W - Inches(0.6), Inches(1.1))
    write(tf, [("From the brief it wrote:", {"bold": True, "color": CORAL}),
               ("\"Ticket T-2101 reports a burning smell and overheating, which is a safety issue and breaches "
                "the 4-hour escalation rule… This must be escalated immediately to product safety.\"",
                {"color": TEXT, "italic": True})], size=SZ_BODY_SM, space_after=Pt(6))
    band(s, BODY_Y + Inches(3.4), "The connection nobody makes when data, docs and tickets live in three different tools.",
         accent=VIOLET)
    notes(s, "CAPSTONE (10 min). Open reports/orbit_march_brief.md after the run.")


def s46_week(deck):
    s = deck.slide()
    title(s, "Week 12 in one slide", eyebrow_text="Recap", accent=CYAN)
    y = table(s, M_L, BODY_Y + Inches(0.1), CONTENT_W,
              ["Session", "You built", "The lesson that stuck"],
              [["1", "a review pipeline — no agent", "counting is code; most jobs are pipelines"],
               ["2", "an analyst agent + middleware", "units and denominators; the model can't see its chart"],
               ["3", "agentic RAG + MCP", "combine sources; check the trajectory; guard at the layer that enforces"]],
              col_ratios=[0.4, 1.3, 2.0], row_h=Inches(0.7), accent=CYAN, size=Pt(13))
    band(s, y + Inches(0.3), "Next: LangGraph. create_agent was a prebuilt graph all week. Now you draw your own.",
         accent=CYAN)
    notes(s, "RECAP (3 min).")


def s47_qna(deck):
    qna(deck, ["03_agentic_rag_mcp.ipynb — try exercise 1: break a description and rerun the routing eval.",
               "Next week: LangGraph — state, nodes, edges, interrupts, and teams of agents."],
        ["“Which vector database should I use?”", "“Is text-to-SQL safe in production?”",
         "“When should I turn off parallel calls?”"], MINT)
