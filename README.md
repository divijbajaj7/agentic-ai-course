# Agentic AI — course material

Teaching material for four weeks on building AI agents, from a hand-written loop to
multi-agent graphs. Each week is a self-contained folder: a deck (built from Python), runnable
notebooks saved **with their outputs**, and the code the notebooks need.

Everything was verified end to end against the real APIs before being taught.

| Folder | Topic | Sessions | Built |
|---|---|---|---|
| [`week10`](week10) | Agentic AI fundamentals + **MCP** | 2 | an agent from scratch (no framework), agent evaluation, an MCP server with FastMCP |
| [`week11`](week11) | **OpenAI Agents SDK** | 2 | a travel concierge: tools, handoffs, guardrails, sessions, approvals, and a voice agent |
| [`week12`](week12) | **LangChain v1** | 3 | a review-intelligence pipeline, a data-analyst agent with middleware, agentic RAG + MCP |
| [`week13`](week13) | **LangGraph** | 3 | a support-ticket router, a self-repairing code agent with human sign-off, a multi-agent blog team |
| [`session-01-agents-intro`](session-01-agents-intro) | Earlier intro session: what an agent is, the patterns, CrewAI | 1 | deck only (rebuildable from `build/`) |

The running example from week 12 onwards is **Nimbus**, a fictional Indian consumer-electronics
brand, so the data and the questions carry across sessions.

## Getting started

```bash
cd week12                      # or any week
pip install -r requirements.txt
cp .env.example .env           # add your own OPENAI_API_KEY (week 10 and 12 also use TAVILY_API_KEY)
jupyter lab notebooks/
```

Every notebook is standalone: it generates its own data and runs top to bottom. The saved
outputs are from real runs, so you can read a notebook without running anything.

Models are pinned per week (`gpt-4.1-mini` throughout) and library versions are pinned in each
`requirements.txt` — these frameworks move fast, and the notebooks were verified against those
exact versions.

## How the decks are built

The `.pptx` files are generated from Python with `python-pptx`, not edited by hand:

```bash
cd week13 && python3 build/build_deck.py
```

`build/theme.py` holds the palette, type scale and drawing primitives; `build/slides_s*.py`
holds the content, one function per slide. Change a colour once and every slide follows.
Every slide carries speaker notes with a minute budget.

## How the notebooks are built

Notebooks are written as plain text (`notebooks/src/*.src`) and compiled to `.ipynb`, which
keeps diffs readable:

```bash
python3 tools/nbsrc.py notebooks/src/01_foo.src notebooks/01_foo.ipynb
python3 tools/nbrun.py notebooks/01_foo.ipynb      # executes every cell like Jupyter
```

## A note on what's in here

Each week's README lists the things that went wrong while building the material — a model
inventing counts, guardrails that didn't fire on a handoff, an agent passing every test with
unmergeable code, an editor silently deleting a section a human had approved. Those failures
are the teaching material, so they're documented rather than cleaned up.

No API keys are in this repository. Every week has a `.env.example` with placeholders.
