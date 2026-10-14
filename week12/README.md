# Week 12 — LangChain v1

Three sessions, one running company: **Nimbus**, a fictional Indian consumer-electronics brand.
Each session answers a question the last one couldn't.

```
LangChain - Week 12.pptx                  47 slides (S1: 1–17, S2: 18–33, S3: 34–47), speaker notes on every slide
notebooks/01_langchain_components.ipynb   Session 1 — the parts, and a pipeline with no agent
notebooks/02_agents_create_agent.ipynb    Session 2 — create_agent, middleware: a data analyst
notebooks/03_agentic_rag_mcp.ipynb        Session 3 — agentic RAG over docs + SQL + web, and MCP
build/  tools/                            regenerate the deck and notebooks from source
```

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env          # OPENAI_API_KEY; TAVILY_API_KEY for session 3's web search
```

**LangChain v1 removed a lot.** `LLMChain`, `SequentialChain`, `RetrievalQA`,
`ConversationBufferMemory` and `AgentExecutor` are gone from `langchain` (they live in
`langchain-classic`). Most tutorials online — and older course notebooks — still use them.
Session 1's slide 5 maps each one to its replacement.

**Anaconda `base`:** every notebook carries the Brotli fix from Week 11. Installing these
pins into `base` is safe — verified in a clone of `base` — and it repairs the
`langchain-openai` ↔ `openai` 3.x conflict left by Week 11's install. Session 3's
filesystem MCP server needs Node (`npx`); the notebook skips it if Node is missing.

## The arc

| Session | Question | Built | The lesson that stuck |
|---|---|---|---|
| 1 | "What are customers complaining about?" | a review-intelligence pipeline over 36 reviews (English + Hinglish) | most jobs are pipelines; counting is code |
| 2 | "Why did Orbit's rating drop?" | an analyst agent with safe tools, memory, middleware | give the model units and denominators; it can't see its own chart |
| 3 | "Was it the firmware?" | agentic RAG over docs + read-only SQL + web, plus MCP | combine sources; check the trajectory; guard at the layer that enforces |

The sales data hides a story (Orbit firmware 2.3, 5 Mar → fixed 10 Apr) that the agent
discovers in Session 2 and explains in Session 3.

## Things that go wrong live — and are the lesson

Every one of these happened while building and verifying the notebooks. The markdown
teaches each, so they don't strand you in class.

**Session 1**
- The model reported "mentioned in 120 reviews" for a product with 12. Counts now come from pandas.
- `RunnableParallel` hands every branch the same input — a model can't read a dict (`itemgetter` fixes it).

**Session 2**
- A lazy agent: one tool call, then speculation. The investigation prompt takes it to ~12 calls.
- INR revenue reported in dollars; "60% returns" from five orders. Tools now return units and `n_orders`.
- It guessed the data was from 2023. The prompt now states what the data covers.
- `PIIMiddleware` redacted an email → the report was "sent" to `[REDACTED_EMAIL]`, and approved.
- A chart tool returned only a path; the agent emailed the opposite of the truth. Tools now return the plotted numbers.
- LangChain halts on tool exceptions (the SDK doesn't) — `ToolErrorMiddleware` controls it.
- A model-call limit is not a cost cap: 3 model calls ran 20 tools.

**Session 3**
- Parallel tool calls wrote SQL *before* the release notes came back, and guessed the dates.
  `parallel_tool_calls=False` fixed it; `check_windows()` is how we found it.
- MCP tools are async-only; the model doesn't know the server's root folder (it wrote `reports/reports/`).

## Rebuilding

```bash
python3 build/build_deck.py
python3 tools/nbsrc.py notebooks/src/02_agents_create_agent.src notebooks/02_agents_create_agent.ipynb
python3 tools/nbrun.py notebooks/02_agents_create_agent.ipynb     # runs every cell like Jupyter
```
