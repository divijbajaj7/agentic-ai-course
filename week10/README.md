# Week 10 — Agentic AI + MCP

Two sessions. Day 1 builds an agent from scratch with no framework; Day 2 puts its
tools behind MCP.

```
Agentic AI and MCP - Week 10.pptx    85 slides, both sessions, speaker notes on every slide
notebooks/                           the code students run
mcp_server/                          the Day 2 server + client
build/                               regenerate the deck from source
tools/                               regenerate the notebooks from source
```

---

## Setup (5 minutes)

```bash
pip install -r requirements.txt
cp .env.example .env          # then paste your keys in
python3 mcp_server/seed_data.py
```

`.env` holds both keys, so nothing is hard-coded in a notebook:

| Key | Needed for | Where |
|---|---|---|
| `OPENAI_API_KEY` | everything | <https://platform.openai.com/api-keys> |
| `TAVILY_API_KEY` | the web-search tool, notebooks 01–02 | <https://tavily.com> — free tier is plenty |

Every notebook loads `.env` automatically and prompts for anything missing, so Colab
works too. Day 2 needs **Node** as well, for the MCP Inspector (`npx` fetches it).

---

## Session 1 — Agentic AI (3h + 30m Q&A)

Deck slides **1–57**.

| § | Slides | Min | |
|---|---|---|---|
| 00 | 1–3 | 5 | Open, the week 1–13 roadmap, agenda |
| 01 | 4–9 | 20 | **Three architectures** — LLM-only / RAG / agent, and when each is right |
| 02 | 10–17 | 25 | Definition, four pillars, **the agent loop (ReAct)** |
| 03 | 18–28 | 30 | Planning · tools · **a tool is a JSON schema** · memory · action |
| 04 | 29–35 | 35 | **n8n demo**, then **notebook 01 built live** |
| 05 | 36–42 | 25 | Five agentic patterns + the autonomy ladder |
| 06 | 43–47 | 20 | Prompt → **context engineering**, tool descriptions, context budget |
| 07 | 48–54 | 25 | **Outcome vs trajectory**, LLM-as-judge, human-in-the-loop, checklist |
| 08 | 55–57 | 5 | Recap, MCP teaser, Q&A |

**`notebooks/01_agent_from_scratch.ipynb`** — the centrepiece. Framework-free.

1. The wall — ask for live info, watch it fail or fabricate
2. Manual retrieval — *you* decided to search
3. Hand the decision over — a tool schema; the model only **asks**
4. **The loop** — `while` + dispatch + `max_steps`. ~40 lines. *Make them type this one.*
5. Three tools, so routing is a real choice
6. Memory — `messages`, then `save_note` / `read_notes`
7. Trace the trajectory, with token and cost counters
8. Guardrails — step cap, budget cap, and `send_email` behind a human gate

**`notebooks/agentic_patterns_and_context.ipynb`** — backs sections 05 and 06.
Part A runs the same support ticket up all five rungs of the ladder and prints a
cost/latency comparison. Part B covers system-prompt anatomy (six blocks, run with and
without), watching the context window grow turn by turn, and the two fixes — shaping
tool output, and summarise-and-drop.

**`notebooks/measuring_agents.ipynb`** — 10-task eval set, trajectory scoring (free,
deterministic), an LLM judge with anchored rubric, a **live demo of position bias** and
its fix, then a head-to-head proving that vague tool descriptions cost money.

---

## Session 2 — MCP (3h)

Deck slides **58–85**.

| § | Slides | Min | |
|---|---|---|---|
| 09 | 58–65 | 20 | The M×N problem, **the LSP parallel**, MCP vs function calling |
| 10 | 66–71 | 25 | Host/client/server, **three primitives**, transports, the handshake |
| 11 | 72–78 | 45 | FastMCP, build the server, **three ways to test it** |
| 12 | 79–85 | 20 | Ecosystem, **security**, when not to use MCP, roadmap, Q&A |

**`mcp_server/incident_server.py`** — an engineering incident copilot over 40 synthetic
incidents and 6 runbooks. Fully offline; fixed random seed, so every student's demo
matches yours.

- **6 tools** — `list_services`, `search_incidents`, `get_incident`, `search_runbooks`,
  `service_health`, `create_ticket` *(the only write)*
- **3 resources** — `runbook://{service}`, `incidents://recent`, `incidents://open`
- **2 prompts** — `/triage`, `/postmortem_draft`

Test it three ways, in this order:

```bash
# 1. Inspector — browser UI, no API key. Always start here.
npx @modelcontextprotocol/inspector python3 mcp_server/incident_server.py

# 2. Claude Desktop / Cursor — see mcp_server/claude_desktop_config.json
#    Absolute paths only. Fully restart the app.

# 3. A real LLM — yesterday's loop, tools discovered over MCP
python3 mcp_server/client_demo.py
python3 mcp_server/client_demo.py "which service has the most open incidents?"
```

**`notebooks/03_mcp_client_with_llm.ipynb`** — connect, discover, and drive the server
with an LLM. The punchline: **two lines differ** from notebook 01. Also covers
resources, prompts, and a human gate on writes.

**`notebooks/04_build_mcp_server_stepwise.ipynb`** — builds the server one decorator at
a time, testing each tool as a plain function first. Use it instead of live-coding in
an editor if you prefer.

---

## Notebook order

```
01_agent_from_scratch.ipynb            sections 02-04  (the loop, by hand)
agentic_patterns_and_context.ipynb     sections 05-06  (patterns, context engineering)
measuring_agents.ipynb                 section  07     (eval, judge, biases)
mcp_client_with_llm.ipynb              session 2       (drive the MCP server)
04_build_mcp_server_stepwise.ipynb     session 2       (build it decorator by decorator)
```

## Teaching notes

- **Every slide has speaker notes** with a section label and a minute budget. Session 1's
  budgets sum to ~180 min.
- The deck is a **spine, not the lesson** — it assumes you are working on the whiteboard.
- **Demo order matters on Day 1.** n8n first (the shape, no syntax), notebook second
  (no magic underneath). Slide 31 is the hinge table that connects them.
- **If you run short on Day 1:** cut slide 35 (reality check) first, then the long-term
  memory half of notebook cell 6. Keep the human gate — it sets up section 07.
- **If you run short on Day 2:** cut resources and prompts (steps 5–6). Tools are the
  substance. Never cut the security slide.
- **Three failures the lab will hit:** wrong Python interpreter; `@mcp.tool` without
  parentheses; a stray `print()` corrupting the stdio stream. Slide 76 pre-empts all three.

## Rebuilding

```bash
python3 build/build_deck.py        # deck  -> Agentic AI and MCP - Week 10.pptx
python3 tools/build_nb01.py        # and build_nb02 / 03 / 04
```

Edit `build/theme.py` for the look, `build/slides_s1.py` / `slides_s2.py` for content.
Slides are ordered by function name (`sNN_*`), so renumbering reorders the deck.
