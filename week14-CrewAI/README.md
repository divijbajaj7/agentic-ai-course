# Week 14 · CrewAI: a simple app vs an app that struggles with state

Two sessions and an office hours slot. One running project: the **travel concierge** from the
Agents SDK week (flight, hotel, visa specialists plus a lead concierge), rebuilt as a CrewAI crew.
The audience is new to agents, so Session 1 starts from "what is an AI agent".

```
CrewAI - Week 14.pptx                      one deck: Session 1 = slides 1-22, Session 2 = slides 23-40
                                           speaker notes (timings, what to say) on every slide
notebooks/01_crewai_foundations.ipynb      Session 1: LLM vs agent, tools, a 4-agent crew, structured output, manager
notebooks/02_multiturn_state.ipynb         Session 2: one 4-turn conversation, 4 ways to keep state, measured
build/  tools/                             regenerate the deck and notebooks from source
```

Both notebooks are saved **with outputs** from a real run, so you can teach from them before
running anything. Reruns give different wording and sometimes different results: the markdown
says where to expect that.

## Setup

CrewAI pins a lot of dependencies, so use its own environment rather than Anaconda `base`:

```bash
python3 -m venv ~/.venvs/week14-crewai
~/.venvs/week14-crewai/bin/pip install -r requirements.txt
~/.venvs/week14-crewai/bin/python -m ipykernel install --user --name week14-crewai --display-name "Week 14 · CrewAI"
cp .env.example .env            # OPENAI_API_KEY is all this week needs
```

Then pick the **Week 14 · CrewAI** kernel in Jupyter. (On this machine it is already installed.)

**API key.** `.env` holds the same OpenAI key as weeks 10 to 13 (tested, working). The OpenRouter
key found elsewhere is valid but has **no credits left** (HTTP 402), so the notebooks use OpenAI
directly. Model: `gpt-4.1-mini`. A full run of both notebooks costs well under a dollar.

## Session 1: CrewAI fundamentals (2.5 h teaching + 30 min Q&A) · slides 1-22 · notebook 01

| Time | Block | Material |
|---|---|---|
| 0:00 | What is an AI agent: LLM alone, then LLM + Planning + Memory + Tools | slides 3-10 |
| 0:35 | CrewAI concepts: Agent, Task, Tool, Crew, Process; our crew; notebook gotchas | slides 11-17 |
| 1:05 | Hands-on 1: plain LLM, tools, first agent | notebook 01 · Parts 1-4 |
| 1:30 | Break | |
| 1:40 | Hands-on 2: four specialists, `context`, Dubai, structured output | Parts 5-7 |
| 2:15 | Hierarchical process; the follow-up question that breaks it | Parts 8-9 · slides 20-21 |
| 2:30 | Q&A | slide 22 |

## Session 2: a multi-turn app that struggles with state (2.5 h + 30 min Q&A) · slides 23-40 · notebook 02

The same crew, the same 4-turn conversation, graded by code, run four ways:

| Time | Block | Material |
|---|---|---|
| 0:00 | Recap; what a conversation must remember; the 4-turn test | slides 25-27 |
| 0:20 | A · naive: one `kickoff()` per message | Part 1 · slide 29 |
| 0:40 | B · paste the history into every task | Part 2 · slide 30 |
| 1:05 | C · CrewAI memory (`Memory()`, LanceDB) and the cross-user leak | Part 3 · slide 32 |
| 1:30 | Break | |
| 1:40 | D · a Flow with typed state, `@router`, `@persist` | Part 4 · slides 34-35 |
| 2:15 | Scoreboard; why CrewAI struggles; when to use it | Parts 5-6 · slides 36-38 |
| 2:30 | Q&A, then office hours | slides 39-40 |

## Office hours (doubt clearing, networking)

Suggested 60 minutes:

- **0:00 to 0:30, doubts.** Go through failing cells first, then the exercises at the end of
  each notebook. Good ones to solve live: notebook 02 exercise 1 (branching state) and
  exercise 3 (memory scoped per traveller).
- **0:30 to 0:45, "your crew".** Each person names one job in their work that is a single-pass
  crew (report, plan, analysis) and one that needs state. Sketch the state for the second.
- **0:45 to 1:00, networking.** Pair people with similar use cases.

## Things that happen live, and are the lesson

All found while building and running these notebooks with `crewai==1.15.54`.

**Setup**
- `crew.kickoff()` **fails inside Jupyter**: "Agent execution was invoked synchronously from
  within a running event loop". Notebooks use `await crew.kickoff_async(...)`. Scripts can use `kickoff()`.
- Sharing one `LLM` object across agents made `token_usage` count every call once per agent
  (the first Goa run reported ~14k tokens; the real number is ~2.6k). Use a fresh `LLM` per agent.

**Session 1**
- The plain LLM said it has no live data, then listed five Goa hotels it never checked.
- In one run the Visa Advisor answered Goa **without calling `check_visa`** (right answer, no lookup).
- In one run the structured `summary` said ₹15,590 while the fields add up to ₹15,290.
- Hierarchical used 1.7x the tokens of sequential, and the manager **never asked the Visa Advisor**.
- The follow-up "cheaper than before" got a request for all the details again: a crew run has no past.

**Session 2** (saved run; same 4 turns, graded by code)

| Approach | Correct | Tokens | Notes |
|---|---|---|---|
| A naive kickoff per message | 1/4 | 7,186 | turns 2-4 ask for all the details again |
| B history in every task | 2/4 | 18,439 | tokens climb every turn; turn 3 invented "no return flights" |
| C `Memory()` | 2/4 | 37,473 | most expensive; 8 near-duplicate facts, no "current trip" |
| D Flow + typed state + `@persist` | 4/4 | 11,746 | turn 2 reran only the hotel crew |

- A router label can't share a name with its listener (`"replan"` + `def replan`): the Flow refuses to build.
- The intake LLM read "same dates" as `date: ""` and **wiped the form**; turns 3 and 4 failed until a
  one-line state rule (empty never overwrites known) was added. The notebook teaches it.
- Memory writes happen in the background: call `memory.drain_writes()` before the next turn.

## Rebuilding

```bash
~/.venvs/week14-crewai/bin/python build/build_deck.py            # needs python-pptx (in requirements)
python3 tools/nbsrc.py notebooks/src/02_multiturn_state.src notebooks/02_multiturn_state.ipynb
cd notebooks && jupyter nbconvert --to notebook --execute --inplace \
    --ExecutePreprocessor.kernel_name=week14-crewai 02_multiturn_state.ipynb
```

Measured numbers shown on slides live in `build/results.py`; update them if you rerun.
Notebook 02 writes `notebooks/.crewai_storage/` (memory + flow state); it is git-ignored and
deleted at the start of every run.
