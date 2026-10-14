# Week 11 — OpenAI Agents SDK

Two sessions. One running project: a **travel concierge** that grows from one agent into a
guarded, multi-agent team with human approval and a voice.

```
OpenAI Agents SDK - Week 11.pptx          42 slides (S1: 1–23, S2: 24–42), speaker notes on every slide
notebooks/01_agents_sdk_foundations.ipynb Session 1
notebooks/02_multi_agent_guardrails.ipynb Session 2
notebooks/03_voice_concierge.ipynb        Session 2 finale
voice_live.py                             live-microphone voice demo (instructor)
build/  tools/                            regenerate the deck and notebooks from source
```

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env        # OPENAI_API_KEY is all you need this week
```

**Pins that matter:** `openai-agents==0.22.3` (the SDK renames things between releases), and
`mcp<2` — `mcp` 2.x removed `mcp.server.fastmcp` (FastMCP was renamed to `MCPServer`).

**Running in Anaconda `base`?** Two things, both handled in the notebooks:
- `openai` 3.x + Anaconda's old `brotli` 1.0.9 throws `TypeError: process() takes no keyword arguments`.
  Each notebook's setup cell patches this (the fix Cursor found).
- Don't install `openai-agents[voice]` there: that extra forces `numpy>=2`, which breaks Anaconda's
  pandas / matplotlib / scikit-learn. The voice notebook works on numpy 1.26 without it.

**All travel data is simulated.** Flights, hotels and visa rules are small Python lists the
tools filter — reproducible, free, and nobody books a real seat mid-demo. The only live calls
are to OpenAI (models, web search, speech). Going real later only changes a tool's body.

## Session 1 — foundations (2.5h) · slides 1–23 · notebook 01

| Time | Block | Notebook |
|---|---|---|
| 0:00 | The bridge: Week 10 → SDK | — |
| 0:15 | What the SDK is | — |
| 0:35 | One agent: Agent, Runner, instructions, structured output, streaming | Parts 1–4 |
| 1:05 | Tools: function, hosted, agent-as-tool, MCP | Parts 5–8 |
| 1:50 | Memory and context: sessions, context vs prompt | Parts 9–10 |
| 2:15 | Tracing, concierge v1, what's missing | Parts 11–12 |

## Session 2 — multi-agent, guardrails, approvals, voice (2.5h) · slides 24–42

| Time | Block | Notebook |
|---|---|---|
| 0:10 | Handoffs | 02 · Parts 1–3 |
| 0:40 | Handoff vs agent-as-tool | 02 · Part 4 |
| 0:55 | Guardrails: input, output, tool | 02 · Part 5 |
| 1:40 | Human approval: pause, approve, resume | 02 · Part 6 |
| 2:00 | Capstone: concierge v2 | 02 · Part 7 |
| 2:15 | Voice | 03 |

## Things that happen live — and are the lesson

These came up while verifying the notebooks. The markdown teaches each one, so none of them
leave you stranded if they happen in class.

- **"Please try again."** The SDK's default tool-error message made the model retry a dead API.
- **The Diwali question.** Dynamic instructions fix *today's* date; the model still guesses Diwali's.
- **v1 offers to book** although its rules forbid it — instructions are requests, not enforcement.
- **A dead-end handoff loops.** A desk that can only answer a third of a request called its one
  tool 9 times until `max_turns` stopped it.
- **`"hi!"` blocked** by the cheap topic checker — guardrails are classifiers and need evals.
- **Three guardrail traps** (slide 34): guardrails run only on the *first* agent of a run; they
  see the whole session history; and a blocked message is still saved to the session.
- **Streaming voice barely helped** — most of the latency is before the first word exists.

## Rebuilding

```bash
python3 build/build_deck.py
python3 tools/nbsrc.py notebooks/src/01_agents_sdk_foundations.src notebooks/01_agents_sdk_foundations.ipynb
python3 tools/nbrun.py notebooks/01_agents_sdk_foundations.ipynb     # executes every cell, like Jupyter
```

Notebook sources in `notebooks/src/*.src` are plain text (`<<<md>>>` / `<<<code>>>` markers),
so there's no string escaping to fight.
