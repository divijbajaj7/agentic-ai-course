"""Week 12 · Session 1 — LangChain v1 building blocks."""

from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

from theme import (AMBER, BG_DEEP, CORAL, CYAN, MINT, PANEL, PANEL_HI, STROKE, STROKE_HI, TEXT,
                   TEXT_DIM, TEXT_MUTE, VIOLET, BODY_Y, CONTENT_W, FONT_MONO, M_L, M_R, W,
                   SZ_BODY, SZ_BODY_SM, SZ_EYEBROW,
                   arrow, badge, card, code_block, cols, diag_box, label, rect, subtitle, table,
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
    s = title_slide(deck, "Week 12  ·  Session 1 of 3", "LangChain",
                    "The parts — and when you don't need an agent",
                    ["Models, prompts, structured output, LCEL and tools.",
                     "Project: a review-intelligence pipeline over a CSV. No agent required."], CYAN)
    notes(s, """
OPEN (2 min). Frame the week: session 1 is the parts, session 2 is agents built from the
parts, session 3 is agentic RAG and MCP. Today ends with a real pipeline that deliberately
has no agent in it.
""")


def s02_arc(deck):
    s = deck.slide()
    title(s, "Three ways to build the same thing", eyebrow_text="The arc", accent=CYAN)
    xs, w = cols(3, gap=Inches(0.3))
    for x, (wk, name, what, accent) in zip(xs, [
        ("Week 10", "By hand", "a while loop, a schema, a dispatch dict. You saw every moving part.", MINT),
        ("Week 11", "OpenAI Agents SDK", "the loop, packaged. Small, OpenAI-first, model-driven.", VIOLET),
        ("Week 12", "LangChain", "a library of interchangeable parts, any provider. Agents are one thing you build from them.", CYAN),
    ]):
        rect(s, x, BODY_Y + Inches(0.3), w, Inches(2.6), fill=PANEL_HI if wk == "Week 12" else PANEL,
             line=accent if wk == "Week 12" else STROKE)
        label(s, x + Inches(0.26), BODY_Y + Inches(0.55), w - Inches(0.52), wk.upper(), color=accent,
              size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
        _, tf = textbox(s, x + Inches(0.26), BODY_Y + Inches(0.9), w - Inches(0.52), Inches(0.4))
        write(tf, name, size=Pt(18), color=TEXT, bold=True, space_after=0)
        _, tf = textbox(s, x + Inches(0.26), BODY_Y + Inches(1.5), w - Inches(0.52), Inches(1.3))
        write(tf, what, size=SZ_BODY_SM, color=TEXT_DIM, space_after=0)
    band(s, BODY_Y + Inches(3.2), "Same loop underneath all three. Next, LangGraph lets you draw the loop yourself.",
         accent=CYAN)
    notes(s, "ARC (2 min). The reason to learn LangChain after the SDK: provider freedom and a huge integration library.")


def s03_agenda(deck):
    s = agenda(deck, "Two and a half hours", [
        ("0:00", "What LangChain is now", "15 min", "The package map, and what v1 removed", CYAN),
        ("0:15", "Models and messages", "20 min", "init_chat_model, any provider, invoke/batch/stream", CYAN),
        ("0:35", "Prompts and structured output", "25 min", "Templates, partials, history, typed results", VIOLET),
        ("1:00", "LCEL", "30 min", "The pipe, parallel, assign, routing", MINT),
        ("1:30", "Break", "15 min", "", TEXT_MUTE),
        ("1:45", "Tools, without an agent", "10 min", "bind_tools: the model only asks", AMBER),
        ("1:55", "Project: review intelligence", "35 min", "CSV in, report out — a pipeline, no agent", CORAL),
    ], CYAN)
    notes(s, "AGENDA (1 min). Notebook: 01_langchain_components.ipynb.")


def s04_what_it_is(deck):
    s = deck.slide()
    title(s, "LangChain in 2026 is a set of packages", eyebrow_text="What it is", accent=CYAN)
    y = table(s, M_L, BODY_Y + Inches(0.05), CONTENT_W,
              ["Package", "What's in it", "You'll use it for"],
              [["langchain-core", "the interfaces: Runnable, messages, prompts, tools", "everything, indirectly"],
               ["langchain", "init_chat_model, create_agent, middleware", "models and agents"],
               ["langchain-openai, -anthropic, …", "one package per provider", "the actual model client"],
               ["langgraph", "the runtime underneath create_agent", "memory, interrupts — and Week 13"],
               ["langchain-classic", "the old chains, memory, AgentExecutor", "reading old tutorials only"]],
              col_ratios=[1.1, 1.5, 1.1], row_h=Inches(0.56), accent=CYAN, size=Pt(12))
    band(s, y + Inches(0.2), "Parts from any provider, snapped together — plus an agent builder that runs on LangGraph.",
         accent=CYAN)
    notes(s, """
PACKAGES (5 min). The single biggest source of confusion is that tutorials mix these up.
Most errors learners hit this week will be "cannot import X from langchain" — X moved to
langchain-classic or langchain-core.
""")


def s05_v1(deck):
    s = deck.slide()
    title(s, "If you learned LangChain before late 2025", eyebrow_text="What v1 removed", accent=CORAL)
    badge(s, W - M_R - Inches(1.6), Inches(0.66), "photograph this", color=CORAL)
    y = table(s, M_L, BODY_Y - Inches(0.05), CONTENT_W,
              ["Old (now gone from langchain)", "Use instead", "Session"],
              [["LLMChain", "prompt | llm | parser   (LCEL)", "today"],
               ["SequentialChain / SimpleSequentialChain", "a | b | c", "today"],
               ["RouterChain / MultiPromptChain", "a function that returns the next Runnable", "today"],
               ["PydanticOutputParser + format instructions", "llm.with_structured_output(Model)", "today"],
               ["ConversationBufferMemory", "MessagesPlaceholder + a checkpointer", "session 2"],
               ["AgentExecutor / initialize_agent", "create_agent", "session 2"],
               ["RetrievalQA", "retriever | prompt | llm — or an agent with a retriever tool", "session 3"]],
              col_ratios=[1.4, 1.6, 0.6], row_h=Inches(0.5), accent=CORAL, size=Pt(12))
    band(s, y + Inches(0.15), "Verified on langchain 1.4.2: all three old imports fail.", accent=CORAL, h=Inches(0.7))
    notes(s, """
MIGRATION (6 min). Most YouTube tutorials and Stack Overflow answers use the left column.
Tell learners: if a snippet imports from langchain.chains or langchain.memory, it's pre-v1.
The old classes live in langchain-classic for legacy code, but new code shouldn't use them.
""")


def s06_div_parts(deck):
    s = divider(deck, "01", "The parts · 75 minutes", "Models, prompts, output, LCEL",
                "Every one of them is a Runnable: invoke, batch, stream, async.", accent=VIOLET)
    notes(s, "TRANSITION. Notebook Parts 1–4.")


def s07_models(deck):
    s = deck.slide()
    title(s, "One interface, any provider", eyebrow_text="Part 1 · models", accent=VIOLET)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.1), w, Inches(2.5), [
        "from langchain.chat_models import init_chat_model",
        "",
        'llm = init_chat_model("openai:gpt-4.1-mini")',
        '# init_chat_model("anthropic:claude-sonnet-5")',
        '# init_chat_model("google_genai:gemini-2.5-flash")',
        '# init_chat_model("ollama:llama3.2")   # local, no key',
        "",
        'llm.invoke("...")   # -> AIMessage (+ usage)',
    ], size=Pt(11))
    y = table(s, xs[1], BODY_Y + Inches(0.1), w,
              ["Method", "Does"],
              [["invoke", "one input"], ["batch", "many inputs, concurrently"],
               ["stream", "token by token"], ["ainvoke / abatch", "async versions"]],
              col_ratios=[0.8, 1.2], row_h=Inches(0.46), accent=VIOLET, size=Pt(12))
    band(s, BODY_Y + Inches(2.9), "Every component — prompt, model, whole chain — has these same four methods. "
                                  "That's the Runnable interface.", accent=VIOLET, h=Inches(0.8))
    notes(s, """
MODELS (10 min). The provider-string is the headline reason teams choose LangChain: swapping
providers is a one-line change. Demo batch vs a for-loop to show concurrency for free.
""")


def s08_prompts(deck):
    s = deck.slide()
    title(s, "Prompts with named holes", eyebrow_text="Part 2 · templates", accent=VIOLET)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.1), w, Inches(3.2), [
        "summarise = ChatPromptTemplate.from_messages([",
        '  ("system", "Summarise for a {audience}"',
        '             " in {words} words."),',
        '  ("human", "Review: {review}"),',
        "])",
        "",
        "for_pm = summarise.partial(audience=\"PM\", words=12)",
        "",
        "chat = ChatPromptTemplate.from_messages([",
        '  ("system", "..."),',
        '  MessagesPlaceholder("history"),   # memory goes here',
        '  ("human", "{question}")])',
    ], size=Pt(10.5))
    bullets(s, xs[1], BODY_Y + Inches(0.3), w, [
        "A template is the unit you version, test and reuse.",
        "partial() fixes some variables now, the rest later.",
        "MessagesPlaceholder is a slot for a whole conversation — the job ConversationBufferMemory used to do.",
        "Templates are Runnables too: invoke one and read the filled messages.",
    ], accent=VIOLET, size=SZ_BODY_SM, step=Inches(0.75))
    notes(s, "PROMPTS (10 min).")


def s09_structured(deck):
    s = deck.slide()
    title(s, "Typed answers from any model", eyebrow_text="Part 3 · structured output", accent=VIOLET)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.1), w, Inches(3.0), [
        "class ReviewAnalysis(BaseModel):",
        '    sentiment: Literal["positive","negative","mixed"]',
        "    issues: list[str]",
        "    category: Literal[\"battery\", \"sound\", ...]",
        "    severity: int = Field(ge=1, le=5)",
        '    language: Literal["english","hinglish","hindi"]',
        "",
        "analyst = llm.with_structured_output(ReviewAnalysis)",
    ], size=Pt(10.5))
    label(s, xs[1], BODY_Y + Inches(0.1), w, "LIVE — A HINGLISH REVIEW", color=TEXT_MUTE, size=SZ_EYEBROW,
          align=PP_ALIGN.LEFT, bold=True)
    rect(s, xs[1], BODY_Y + Inches(0.4), w, Inches(0.9), fill=BG_DEEP, line=STROKE_HI)
    _, tf = textbox(s, xs[1] + Inches(0.24), BODY_Y + Inches(0.55), w - Inches(0.48), Inches(0.7))
    write(tf, "\"Sound quality mast hai but charging case ka hinge 2 weeks mein toot gaya. Bekaar.\"",
          size=SZ_BODY_SM, color=TEXT, italic=True, space_after=0)
    code_block(s, xs[1], BODY_Y + Inches(1.5), w, Inches(1.6), [
        'sentiment = "mixed"',
        'issues    = ["charging case hinge broken"]',
        'category  = "build quality"   severity = 3',
        'language  = "hinglish"',
    ], size=Pt(10.5))
    band(s, BODY_Y + Inches(3.35), "Replaces output parsers + \"format instructions\". Field descriptions are prompt text.",
         accent=VIOLET)
    notes(s, "STRUCTURED (8 min). Literal types constrain categories; Field(ge, le) is validated.")


def s10_lcel(deck):
    s = deck.slide()
    title(s, "LCEL: the pipe", eyebrow_text="Part 4", accent=MINT)
    code_block(s, M_L, BODY_Y + Inches(0.05), CONTENT_W, Inches(0.8), [
        "chain = summarise | llm | StrOutputParser()      # a chain is just parts piped together",
    ], size=Pt(12))
    y = table(s, M_L, BODY_Y + Inches(1.1), CONTENT_W,
              ["Pattern", "LCEL", "Replaced"],
              [["Sequence", "a | b | c", "LLMChain, SequentialChain"],
               ["Parallel fan-out", "RunnableParallel(x=a, y=b)", "parts of MapReduceChain"],
               ["Keep input, add fields", "RunnablePassthrough.assign(new=...)", "input/output juggling"],
               ["Route", "a function that returns the next Runnable", "RouterChain, MultiPromptChain"]],
              col_ratios=[0.9, 1.5, 1.2], row_h=Inches(0.52), accent=MINT, size=Pt(12))
    band(s, y + Inches(0.2), "A chain is a Runnable, so it gets batch, stream and async for free.", accent=MINT)
    notes(s, "LCEL (15 min). Build each pattern live. The routing cell is Week 10's rung 2.")


def s11_gotcha(deck):
    s = deck.slide()
    title(s, "Every parallel branch gets the same input", eyebrow_text="Part 4 · a real gotcha", accent=AMBER)
    xs, w = cols(2, gap=Inches(0.5))
    label(s, xs[0], BODY_Y + Inches(0.02), w, "FAILS", color=CORAL, size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    code_block(s, xs[0], BODY_Y + Inches(0.32), w, Inches(1.5), [
        "RunnableParallel(",
        "    analysis=analyst,            # gets a dict",
        "    one_line=prompt | llm | parser)",
    ], size=Pt(11))
    rect(s, xs[0], BODY_Y + Inches(2.0), w, Inches(1.0), fill=BG_DEEP, line=CORAL)
    _, tf = textbox(s, xs[0] + Inches(0.24), BODY_Y + Inches(2.15), w - Inches(0.48), Inches(0.8))
    write(tf, "ValueError: Invalid input type <class 'dict'>. Must be a PromptValue, str, or list of BaseMessages.",
          size=Pt(10.5), color=CORAL, font=FONT_MONO, space_after=0)
    label(s, xs[1], BODY_Y + Inches(0.02), w, "WORKS", color=MINT, size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    code_block(s, xs[1], BODY_Y + Inches(0.32), w, Inches(1.5), [
        "from operator import itemgetter",
        "RunnableParallel(",
        '    analysis=itemgetter("input") | analyst,',
        "    one_line=prompt | llm | parser)",
    ], size=Pt(11))
    bullets(s, xs[1], BODY_Y + Inches(2.05), w, [
        "A prompt template can read a dict. A model can't.",
        "Pull out the field each branch needs.",
    ], accent=MINT, size=SZ_BODY_SM, step=Inches(0.45))
    band(s, BODY_Y + Inches(3.3), "We hit this building the notebook. Most LCEL errors are a shape mismatch between two parts.",
         accent=AMBER)
    notes(s, "GOTCHA (4 min). Show the error text: learners will see it within the hour.")


def s12_tools(deck):
    s = deck.slide()
    title(s, "Tools without an agent: the model only asks", eyebrow_text="Part 5", accent=AMBER)
    xs, w = cols(2, gap=Inches(0.5))
    code_block(s, xs[0], BODY_Y + Inches(0.1), w, Inches(2.7), [
        "@tool",
        "def get_price(product: str) -> str:",
        '    """Get the current price in INR of a',
        '    Nimbus product."""',
        "    ...",
        "",
        "ai = llm.bind_tools([get_price]).invoke(",
        '    "How much are the Pulse X1 earbuds?")',
    ], size=Pt(11))
    code_block(s, xs[1], BODY_Y + Inches(0.1), w, Inches(2.7), [
        "ai.content     ''",
        "ai.tool_calls  [{'name': 'get_price',",
        "                 'args': {'product': 'Pulse X1'}}]",
        "",
        "# nothing ran.",
        "# running it + looping = the agent part",
    ], size=Pt(11))
    band(s, BODY_Y + Inches(3.1), "Same lesson as Weeks 10 and 11. Next session, create_agent runs the loop for you.",
         accent=AMBER)
    notes(s, "TOOLS (8 min).")


def s13_div_project(deck):
    s = divider(deck, "02", "Project · 35 minutes", "Review intelligence, with no agent",
                "36 reviews in a CSV, English and Hinglish. One report out.", accent=CORAL)
    notes(s, "TRANSITION. Notebook Part 6. Products are fictional (Nimbus).")


def s14_pipeline(deck):
    s = deck.slide()
    title(s, "Five chains and some pandas", eyebrow_text="Part 6 · the pipeline", accent=CORAL)
    y = BODY_Y + Inches(0.45)
    steps = [("reviews.csv", STROKE_HI, False), ("A · analyse\nbatch ×36", VIOLET, True),
             ("B · pandas\ncount, group", MINT, False), ("C · themes\nparallel ×3", VIOLET, True),
             ("E · report", VIOLET, True)]
    xs, w = cols(5, gap=Inches(0.34))
    for i, (x, (t, accent, is_llm)) in enumerate(zip(xs, steps)):
        diag_box(s, x, y, w, Inches(0.95), t, accent=accent, fill=PANEL_HI if is_llm else PANEL, size=Pt(11))
        if i < 4:
            arrow(s, x + w, y + Inches(0.47), x + w + Inches(0.34), y + Inches(0.47), color=STROKE_HI)
    diag_box(s, xs[2], y + Inches(1.5), w, Inches(0.95), "D · triage rule\n(code)", accent=MINT, size=Pt(11))
    diag_box(s, xs[3], y + Inches(1.5), w * 2 + Inches(0.34), Inches(0.95),
             "replies (batch) · or ESCALATE: safety", accent=CORAL, size=Pt(11))
    arrow(s, xs[1] + w // 2, y + Inches(0.95), xs[2], y + Inches(1.97), color=STROKE_HI)
    arrow(s, xs[2] + w, y + Inches(1.97), xs[3], y + Inches(1.97), color=STROKE_HI)
    label(s, M_L, y + Inches(2.7), CONTENT_W, "violet = the model does language work     green = code does the rest",
          color=TEXT_MUTE, size=Pt(11))
    band(s, y + Inches(3.1), "Live: 36 reviews analysed in about 5 seconds, 11 replies drafted, 1 safety escalation.",
         accent=CORAL)
    notes(s, """
PIPELINE (20 min). Walk it left to right with the notebook open. The division of labour is
the lesson: the model classifies, summarises and writes; pandas counts; a regex catches
safety words, because that must never be missed.
""")


def s15_counting(deck):
    s = deck.slide()
    title(s, "\"Mentioned in 120 reviews\" — out of 12", eyebrow_text="Part 6 · what went wrong first",
          accent=CORAL)
    badge(s, W - M_R - Inches(1.6), Inches(0.66), "photograph this", color=CORAL)
    xs, w = cols(2, gap=Inches(0.5))
    label(s, xs[0], BODY_Y + Inches(0.02), w, "FIRST DRAFT: THE MODEL COUNTED", color=CORAL, size=SZ_EYEBROW,
          align=PP_ALIGN.LEFT, bold=True)
    code_block(s, xs[0], BODY_Y + Inches(0.32), w, Inches(2.2), [
        "=== Echo Bar ===   (12 reviews)",
        "- Frequent disconnections:",
        "    mentioned in 120 reviews",
        "- Short Bluetooth range:",
        "    mentioned in 95 reviews",
    ], size=Pt(11))
    label(s, xs[1], BODY_Y + Inches(0.02), w, "FIX: PANDAS COUNTS, THE MODEL DESCRIBES", color=MINT,
          size=SZ_EYEBROW, align=PP_ALIGN.LEFT, bold=True)
    code_block(s, xs[1], BODY_Y + Inches(0.32), w, Inches(2.2), [
        "counts = unhappy[\"category\"].value_counts()",
        "",
        "\"Quote counts ONLY from the table",
        " above and never invent a number.\"",
        "",
        "- Build quality ... 2 reviews",
    ], size=Pt(11))
    band(s, BODY_Y + Inches(2.85), "Worse: the final report repeated the fake numbers with total confidence. "
                                   "Counting is code.", accent=CORAL, h=Inches(0.8))
    notes(s, """
COUNTING (6 min). Real output from building this notebook. The model was asked "how many
reviews mention each problem" and produced 120 for a product with 12 reviews. The report
chain then quoted those numbers as fact.

The lesson generalises: any number a model produces is a guess unless code computed it and
handed it over. Week 10: "don't pay a model to do arithmetic it might get wrong".
""")


def s16_why_no_agent(deck):
    s = deck.slide()
    title(s, "Why this was a pipeline, not an agent", eyebrow_text="The decision", accent=CYAN)
    xs, w = cols(2, gap=Inches(0.5))
    for x, (head, items, accent) in zip(xs, [
        ("Build a pipeline when", ["every step is known in advance",
                                   "the same steps run for every input",
                                   "you want it cheap, fast and unit-testable",
                                   "e.g. classify 10,000 reviews tonight"], MINT),
        ("Build an agent when", ["the next step depends on what you just found",
                                 "the question is open-ended",
                                 "you can accept variable cost and paths",
                                 "e.g. \"why did Orbit's rating drop in March?\""], VIOLET),
    ]):
        rect(s, x, BODY_Y + Inches(0.2), w, Inches(3.2), fill=PANEL, line=accent)
        label(s, x + Inches(0.3), BODY_Y + Inches(0.44), w - Inches(0.6), head, color=accent, size=Pt(18),
              align=PP_ALIGN.LEFT, bold=True, h=Inches(0.4))
        bullets(s, x + Inches(0.34), BODY_Y + Inches(1.05), w - Inches(0.6), items, accent=accent,
                size=SZ_BODY_SM, step=Inches(0.56))
    band(s, BODY_Y + Inches(3.7), "Week 10's ladder: take the lowest rung that works. Next session: the agent.",
         accent=CYAN, h=Inches(0.6))
    notes(s, "DECISION (4 min). The right column's example is next session's opening question.")


def s17_qna(deck):
    qna(deck, ["01_langchain_components.ipynb — rerun it and try the five exercises.",
               "Before next session: think of one question about data that a pipeline couldn't answer."],
        ["“LangChain or the Agents SDK?”", "“Where did ConversationBufferMemory go?”",
         "“Can I run this on a local model?”"], CYAN)
