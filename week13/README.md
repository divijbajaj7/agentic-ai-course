# Week 13 — LangGraph

Three sessions, the same company as Week 12: **Nimbus**, a fictional Indian consumer-electronics
brand. All of Week 12's `create_agent` was secretly a graph; this week learners draw their own.

```
LangGraph - Week 13.pptx                 51 slides (S1: 1–17, S2: 18–34, S3: 35–51), speaker notes on every slide
notebooks/01_langgraph_basics.ipynb      Session 1 — state, nodes, edges, checkpoints: a support-ticket router
notebooks/02_human_in_the_loop.ipynb     Session 2 — interrupt, persistence: a code agent that repairs itself
notebooks/03_multi_agent_teams.ipynb     Session 3 — Send, subgraphs, a supervisor: a blog-writing team
build/  tools/                           regenerate the deck and notebooks from source
```

All three notebooks are saved **with outputs** from a real run, so you can teach from them
before running anything. Rerunning gives different wording and sometimes different paths.
The markdown says where to expect that.

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env          # OPENAI_API_KEY is all this week needs
```

**Anaconda `base`:** every notebook carries the Brotli fix from Week 11. The pins were
dry-run against `base`: they upgrade only the langchain/langgraph packages and add
`langgraph-checkpoint-sqlite`, `sqlite-vec` and `orjson`. numpy, pandas and matplotlib
are untouched. Graph pictures need internet (mermaid.ink); offline, `draw()` prints the
Mermaid text instead.

## The arc

| Session | Question | Built | The lesson that stuck |
|---|---|---|---|
| 1 | "Can a model skip the safety check?" | a ticket router: classify → urgency → escalate, or KB → draft → review → send | draw the graph when the order is policy; test the path |
| 2 | "Can it wait for a person, and fix its own mistakes?" | approve / edit / reject by hand, SqliteSaver, a self-repairing code agent | the tests decide when it's done — and tests aren't the only check you need |
| 3 | "Can a team do it faster?" | Send fan-out, a fact-checking section subgraph, a supervisor, a blog team | know the steps → workflow; check that human decisions survive |

## Things that go wrong live — and are the lesson

Every one of these happened while building and verifying the notebooks.

**Session 1**
- The review loop in the router didn't fire: every draft passed first time. Exercise 3 makes the reviewer stricter.
- Time travel on T-3002 ("what if they were premium?") flipped REPLY SENT → ESCALATED. That's the demo, and it's real.

**Session 2**
- `interrupt()` reruns the node from the top on resume: a side effect before it ran twice (two emails).
- The first support prompt said "a human approves every refund", so in the reject case the model told the
  customer the refund was "pending" without calling the tool. There was nothing to reject.
  The prompt now says a reviewer checks every call.
- With a fully specified ticket, even `gpt-4.1-nano` passed all tests first time, so the repair loop never ran.
  The ticket is now vague, the way real ones are, and the hidden tests are the spec. In rehearsal every first
  attempt failed, and about half the runs asked a human for a hint.
- With an unbounded "ask a human" loop and nano as the coder, the prototype asked for help forever. The human
  step has a budget now (`MAX_HINTS`).
- **The saved run shipped 13/13 passing code with a half-written first version and a second `def` that
  replaced it.** Tests say "correct", not "mergeable" (exercise 6).

**Session 3**
- The constrained section writer never tripped the fact-checker, so the checker had nothing to show.
  Part 2 now shows the same checker catching a "make it exciting" writer inventing "40% longer battery"
  and "0–80% in 30 minutes".
- Parallel section writers repeated each other: three sections explain how to update.
- **The editor, told "under 400 words" and allowed to "remove things", deleted the section the human
  added at the outline stage — and the scripted sign-off approved it.** A code check now reveals it
  (exercise 7 turns it into a node).

## Teaching notes

- Session 2, Part 4 is non-deterministic. If your live run stops at `ask_human`, read the failures
  aloud and write the hint with the room. If it doesn't stop, show the saved outputs.
- Session 2 writes `support_checkpoints.db` and `code_agent.db` next to the notebook; Session 3 writes
  `blog/orbit-firmware-2-3-1.md`. All are git-ignored and safe to delete.
- The code agent runs model-written code in a subprocess with a timeout. That is **not** a sandbox,
  and the notebook says so.

## Rebuilding

```bash
python3 build/build_deck.py
python3 tools/nbsrc.py notebooks/src/02_human_in_the_loop.src notebooks/02_human_in_the_loop.ipynb
python3 tools/nbrun.py notebooks/02_human_in_the_loop.ipynb     # runs every cell like Jupyter
```
