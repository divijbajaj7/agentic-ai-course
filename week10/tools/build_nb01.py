"""Generate notebooks/01_agent_from_scratch.ipynb"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from nbwrite import md, code, write_notebook

HERE = pathlib.Path(__file__).resolve().parent.parent

cells = [
md("""
# Build an AI agent from scratch

**Week 10 · Session 1 · Notebook 01**

No LangChain. No CrewAI. No Agents SDK. Just `openai`, `requests`, and a `while` loop.

By the end of this notebook you will have written — by hand — every part of an agent:

| Pillar | What we build |
|---|---|
| **Planning** | the model choosing its own next step |
| **Tools** | JSON schemas + Python functions |
| **Memory** | a `messages` list, then a note store |
| **Action** | a tool that changes something, behind a human gate |

The whole agent is about forty lines. Everything the frameworks in weeks 11–13 give
you is ergonomics on top of these forty lines.

---

### Keys

Both keys are read from `week10/.env`, so if you are running this from the repo you can
just run the cells. Anything missing is prompted for instead.

- `OPENAI_API_KEY` — <https://platform.openai.com/api-keys>
- `TAVILY_API_KEY` — free tier is plenty, <https://tavily.com>
"""),

code("""
%pip install -q openai tavily-python python-dotenv
"""),

code("""
import os, json, time, getpass
from pathlib import Path
from openai import OpenAI

# Load keys from week10/.env if it exists, otherwise prompt for them.
# Keeping them in one file means you rotate in one place, and nothing is
# pasted into a cell that might get shared.
try:
    from dotenv import load_dotenv, find_dotenv
    load_dotenv(find_dotenv(usecwd=True) or Path.cwd().parent / ".env")
except ImportError:
    pass


def need(var, prompt):
    if not os.environ.get(var):
        os.environ[var] = getpass.getpass(prompt)


need("OPENAI_API_KEY", "OpenAI API key: ")
need("TAVILY_API_KEY", "Tavily API key (free at tavily.com): ")

client = OpenAI()

# One mid-tier model for the whole notebook. Keep the id in a variable, never
# inline -- swapping models is the cheapest experiment you will ever run.
MODEL = "gpt-4.1-mini"

print("ready")
"""),

md("""
---
## Step 1 — The wall

Let's ask a perfectly reasonable question.
"""),

code("""
def ask(question, model=MODEL):
    \"\"\"The simplest possible LLM call. Architecture 1: prompt in, text out.\"\"\"
    resp = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": question}],
    )
    return resp.choices[0].message.content


print(ask("What were the top three AI news stories this week? Give me sources."))
"""),

md("""
Read that answer carefully. You got one of two things:

1. **A refusal** — *"I don't have access to real-time information."* Honest, useless.
2. **Three fluent, specific, completely invented headlines.** Dangerous, because it
   looks exactly like the real thing.

Both are the same failure: **the model has no way to go and look.** Its knowledge is
frozen at its training cutoff, and when it hits that wall it does what it always does
— predicts the most plausible-sounding continuation.

Let's prove the cutoff exists:
"""),

code("""
print(ask("What is today's date? If you are not certain, say so explicitly."))
"""),

md("""
---
## Step 2 — Do the retrieval by hand

We can fix the knowledge problem ourselves. Search the web, paste the results into the
prompt, ask again.

This is **RAG, done manually** — and it works.
"""),

code("""
from tavily import TavilyClient

tavily = TavilyClient(api_key=os.environ["TAVILY_API_KEY"])


def search_web(query: str, max_results: int = 5) -> str:
    \"\"\"Search the live web and return a compact, model-friendly digest.\"\"\"
    res = tavily.search(query=query, max_results=max_results)
    lines = []
    for r in res["results"]:
        # Shape the output HERE, in your code. Never hand a model a raw API
        # response -- it is the fastest way to fill a context window with noise.
        lines.append(f"- {r['title']}\\n  {r['url']}\\n  {r['content'][:300]}")
    return "\\n".join(lines) or "No results."


results = search_web("top AI news this week")
print(results[:1200])
"""),

code("""
grounded = ask(f\"\"\"Using ONLY the search results below, give the top three AI news
stories with their source URLs.

SEARCH RESULTS:
{results}
\"\"\")
print(grounded)
"""),

md("""
That worked. But notice what just happened:

> **You** decided a search was needed.
> **You** wrote the query.
> **You** decided when to stop searching.

The model made zero decisions about control flow. That is RAG — architecture 2. Useful,
but you are still the one doing the thinking.

---
## Step 3 — Hand the decision over

Now we describe the search function to the model as a **tool** and let *it* decide
whether to call it.

A tool is two things:

1. A **JSON schema** the model reads (name, description, parameters)
2. A **Python function** your code runs when the model asks for it

The `description` field is the important part. It is sent to the model on every single
turn — **it is prompt text with a JSON wrapper.**
"""),

code("""
SEARCH_TOOL = {
    "type": "function",
    "function": {
        "name": "search_web",
        "description": (
            "Search the live web for current information. Use this for ANY question "
            "about events, prices, people or facts that may have changed after your "
            "training cutoff. One focused query per call. "
            "Returns a list of results with title, url and a text snippet."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "A focused search query, as you would type it into Google.",
                },
            },
            "required": ["query"],
        },
    },
}

resp = client.chat.completions.create(
    model=MODEL,
    messages=[{"role": "user", "content": "What were the top AI news stories this week?"}],
    tools=[SEARCH_TOOL],
)

msg = resp.choices[0].message
print("content     :", msg.content)
print("tool_calls  :", msg.tool_calls)
"""),

md("""
### Read that output again — this is the single most misunderstood thing about agents

`content` is `None`. The model did **not** answer.

`tool_calls` contains a request: *"please run `search_web` with `{"query": "..."}`"*.

**The model did not search anything.** It cannot. It has no network, no shell, no
filesystem — it is a text predictor in a data centre. All it did was emit a structured
string asking *you* to do something.

Nothing has actually run yet. Let's run it:
"""),

code("""
call = msg.tool_calls[0]
args = json.loads(call.function.arguments)

print("The model asked for:", call.function.name, args)
print()
print(search_web(**args)[:600])
"""),

md("""
---
## Step 4 — The loop

We now have all the pieces. One call isn't enough though — after the search comes back
the model needs another turn to *read* it, and it might want to search again.

So: wrap it in a loop.

**This is the cell that matters. Type it, don't just run it.**
"""),

code("""
TOOLS = [SEARCH_TOOL]
DISPATCH = {"search_web": search_web}

SYSTEM = \"\"\"You are a research assistant for an engineering team.

TOOL POLICY
- Always search before answering anything time-sensitive. Never guess a fact.
- One focused query per search call.

STOPPING CONDITION
- Stop as soon as you have enough evidence to answer. Do not keep searching for more.

OUTPUT
- A short answer, then a "Sources" list of the URLs you actually used.

FAILURE
- If a tool fails twice, stop and report what you tried. Do not invent a result.\"\"\"

MAX_STEPS = 6


def run_agent(goal, system=SYSTEM, tools=TOOLS, dispatch=DISPATCH,
              max_steps=MAX_STEPS, verbose=True):
    \"\"\"The whole agent. Thought -> Action -> Observation, until it stops.\"\"\"
    messages = [{"role": "system", "content": system},
                {"role": "user", "content": goal}]

    for step in range(1, max_steps + 1):
        # ---- THOUGHT: what should happen next?
        reply = client.chat.completions.create(
            model=MODEL, messages=messages, tools=tools,
        ).choices[0].message
        messages.append(reply)

        # ---- STOP: no tool requested means the model thinks it is done
        if not reply.tool_calls:
            if verbose:
                print(f"[step {step}] done")
            return reply.content

        # ---- ACTION: run every tool the model asked for
        for call in reply.tool_calls:
            name = call.function.name
            args = json.loads(call.function.arguments)
            if verbose:
                print(f"[step {step}] {name}({args})")
            try:
                result = dispatch[name](**args)
            except Exception as exc:              # the agent reads your error message
                result = f"ERROR: {type(exc).__name__}: {exc}"

            # ---- OBSERVATION: feed the result back in
            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": str(result)[:4000],    # truncate: protect the window
            })

    return "Stopped: hit the step budget without reaching an answer."
"""),

code("""
answer = run_agent("What were the top three AI news stories this week? Cite your sources.")
print()
print(answer)
"""),

md("""
**That is an agent.** Forty lines, no framework.

Look at what each part did:

| Line | Pillar |
|---|---|
| `client.chat.completions.create(... tools=tools)` | **planning** — the model picks the next step |
| `dispatch[name](**args)` | **tools** — your code does the actual work |
| `messages.append(...)` | **memory** — the run's working state |
| the `for step in range(...)` loop | the **loop** — and `max_steps` is the guardrail |

Notice there is *nothing intelligent in the loop itself*. The intelligence is one
function call inside it. Everything else is plumbing you just wrote.

---
## Step 5 — More than one tool

With one tool, "choosing a tool" is not really a choice. Let's add two more so routing
becomes a real decision.
"""),

code("""
from datetime import datetime, timezone


def current_datetime() -> str:
    \"\"\"Return the current UTC date and time.\"\"\"
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC (%A)")


def calculator(expression: str) -> str:
    \"\"\"Evaluate an arithmetic expression safely.\"\"\"
    allowed = set("0123456789+-*/(). %")
    if not set(expression) <= allowed:
        return "ERROR: only arithmetic characters are allowed."
    if "**" in expression:                     # 9**9**9 will hang your kernel
        return "ERROR: exponentiation is not allowed."
    try:
        return str(eval(expression, {"__builtins__": {}}, {}))
    except Exception as exc:
        return f"ERROR: {exc}"


DATETIME_TOOL = {
    "type": "function",
    "function": {
        "name": "current_datetime",
        "description": (
            "Get the current UTC date and time. Call this FIRST whenever the question "
            "involves 'today', 'this week', 'now', or any relative date."
        ),
        "parameters": {"type": "object", "properties": {}},
    },
}

CALC_TOOL = {
    "type": "function",
    "function": {
        "name": "calculator",
        "description": (
            "Evaluate an arithmetic expression and return the result. Use this for ANY "
            "calculation instead of doing mental arithmetic -- you get these wrong. "
            "Accepts digits and + - * / ( ) % only."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "expression": {"type": "string",
                               "description": "e.g. '(1234 * 0.18) + 99'"},
            },
            "required": ["expression"],
        },
    },
}

TOOLS = [SEARCH_TOOL, DATETIME_TOOL, CALC_TOOL]
DISPATCH = {"search_web": search_web,
            "current_datetime": current_datetime,
            "calculator": calculator}

print(f"{len(TOOLS)} tools registered")
"""),

code("""
# A question that genuinely needs all three: a date, a search, and arithmetic.
answer = run_agent(
    "Find the current price of one ounce of gold in USD, then tell me what "
    "12.5 ounces would cost. Show the arithmetic.",
    tools=TOOLS, dispatch=DISPATCH, max_steps=8,
)
print()
print(answer)
"""),

md("""
Watch the printed trace. The model chose an **order**: date or search first,
calculator last. Nobody wrote that order. That is pillar 01 — planning — happening in
front of you.

---
## Step 6 — Memory

So far every `run_agent` call starts from scratch. Two kinds of memory fix that.

### 6a. Working memory — the conversation survives turns
"""),

code("""
class Conversation:
    \"\"\"Working memory: the message list, kept alive across turns.\"\"\"

    def __init__(self, system=SYSTEM, tools=TOOLS, dispatch=DISPATCH, max_steps=6):
        self.messages = [{"role": "system", "content": system}]
        self.tools, self.dispatch, self.max_steps = tools, dispatch, max_steps

    def send(self, user_text, verbose=True):
        self.messages.append({"role": "user", "content": user_text})
        for step in range(1, self.max_steps + 1):
            reply = client.chat.completions.create(
                model=MODEL, messages=self.messages, tools=self.tools,
            ).choices[0].message
            self.messages.append(reply)
            if not reply.tool_calls:
                return reply.content
            for call in reply.tool_calls:
                args = json.loads(call.function.arguments)
                if verbose:
                    print(f"  [{step}] {call.function.name}({args})")
                try:
                    out = self.dispatch[call.function.name](**args)
                except Exception as exc:
                    out = f"ERROR: {type(exc).__name__}: {exc}"
                self.messages.append({"role": "tool", "tool_call_id": call.id,
                                      "content": str(out)[:4000]})
        return "Stopped: step budget exhausted."


chat = Conversation()
print(chat.send("Who is the current CEO of OpenAI?"))
print()
print(chat.send("And how long have they been in that role?"))   # <- 'they' only works with memory
"""),

md("""
The second question contains no subject. It only works because the first exchange is
still in `self.messages`. That is all "memory" means here: **a Python list you keep
appending to.**

### 6b. Long-term memory — surviving past the run

Working memory dies when the process ends. Long-term memory is a store the agent can
read and write *through tools*.
"""),

code("""
NOTES = {}          # in a real system: SQLite, Postgres, or a vector store


def save_note(key: str, value: str) -> str:
    \"\"\"Persist a fact for later runs.\"\"\"
    NOTES[key] = value
    return f"Saved note '{key}'."


def read_notes() -> str:
    \"\"\"Read everything previously saved.\"\"\"
    if not NOTES:
        return "No notes saved yet."
    return "\\n".join(f"{k}: {v}" for k, v in NOTES.items())


MEMORY_TOOLS = [
    {"type": "function", "function": {
        "name": "save_note",
        "description": ("Save a durable fact about the user or their project for "
                        "future sessions. Use for preferences, names, and decisions -- "
                        "not for search results."),
        "parameters": {"type": "object",
                       "properties": {"key": {"type": "string"},
                                      "value": {"type": "string"}},
                       "required": ["key", "value"]}}},
    {"type": "function", "function": {
        "name": "read_notes",
        "description": ("Read all previously saved notes. Call this at the START of a "
                        "session to recall context from earlier conversations."),
        "parameters": {"type": "object", "properties": {}}}},
]

ALL_TOOLS = TOOLS + MEMORY_TOOLS
ALL_DISPATCH = {**DISPATCH, "save_note": save_note, "read_notes": read_notes}

# Session one: tell it something worth remembering.
s1 = Conversation(tools=ALL_TOOLS, dispatch=ALL_DISPATCH)
print(s1.send("Remember that our team deploys on Tuesdays and we use Postgres 16."))
print("\\nNOTES store:", NOTES)
"""),

code("""
# Session two: a brand-new Conversation. Working memory is gone; notes are not.
s2 = Conversation(tools=ALL_TOOLS, dispatch=ALL_DISPATCH)
print(s2.send("What day do we deploy, and what database are we on? Check your notes."))
"""),

md("""
---
## Step 7 — Trace the trajectory

Right now we print tool calls. That is not enough to debug a run, and it is nowhere
near enough to *evaluate* one (notebook 02).

Let's record a proper trajectory: every step, every call, tokens and cost.
"""),

code("""
# Rough per-million-token prices. Check current pricing for your model --
# these are here so the *shape* of the cost is visible, not for accounting.
PRICE_IN, PRICE_OUT = 0.40, 1.60


class BudgetExceeded(Exception):
    pass


def run_traced(goal, system=SYSTEM, tools=TOOLS, dispatch=DISPATCH, max_steps=8,
               max_usd=None):
    \"\"\"Same loop, but it returns the trajectory alongside the answer.\"\"\"
    messages = [{"role": "system", "content": system},
                {"role": "user", "content": goal}]
    trace, tok_in, tok_out, t0 = [], 0, 0, time.time()
    answer = None

    def spent():
        return (tok_in / 1e6) * PRICE_IN + (tok_out / 1e6) * PRICE_OUT

    for step in range(1, max_steps + 1):
        resp = client.chat.completions.create(
            model=MODEL, messages=messages, tools=tools,
        )
        tok_in += resp.usage.prompt_tokens
        tok_out += resp.usage.completion_tokens
        reply = resp.choices[0].message
        messages.append(reply)

        # A budget must be checked INSIDE the loop. Checking after the run tells
        # you what you already spent, which is not a cap -- it is a receipt.
        if max_usd is not None and spent() > max_usd:
            trace.append({"step": step, "type": "budget_exceeded"})
            raise BudgetExceeded(
                f"${spent():.5f} > ${max_usd} ceiling after {step} steps."
            )

        if not reply.tool_calls:
            answer = reply.content
            trace.append({"step": step, "type": "final",
                          "thought": "answer is ready"})
            break

        for call in reply.tool_calls:
            args = json.loads(call.function.arguments)
            t = time.time()
            try:
                out, err = dispatch[call.function.name](**args), None
            except Exception as exc:
                out, err = f"ERROR: {exc}", type(exc).__name__
            trace.append({"step": step, "type": "tool", "tool": call.function.name,
                          "args": args, "ms": int((time.time() - t) * 1000),
                          "error": err, "observation": str(out)[:160]})
            messages.append({"role": "tool", "tool_call_id": call.id,
                             "content": str(out)[:4000]})
    else:
        trace.append({"step": max_steps, "type": "step_budget_exceeded"})
        answer = ("Stopped: hit the step budget without reaching an answer. "
                  "See the trace for where it got stuck.")

    cost = (tok_in / 1e6) * PRICE_IN + (tok_out / 1e6) * PRICE_OUT
    return {
        "answer": answer,
        "trace": trace,
        "steps": len([t for t in trace if t["type"] == "tool"]),
        "tools_used": [t["tool"] for t in trace if t["type"] == "tool"],
        "tokens": {"in": tok_in, "out": tok_out},
        "cost_usd": round(cost, 5),
        "seconds": round(time.time() - t0, 1),
    }


def show(result):
    for t in result["trace"]:
        if t["type"] == "tool":
            flag = f" !{t['error']}" if t["error"] else ""
            print(f"  [{t['step']}] ACTION      {t['tool']}({t['args']}){flag}")
            print(f"      OBSERVATION {t['observation'][:110]}...")
        else:
            print(f"  [{t['step']}] {t['type'].upper()}")
    print(f"\\n  {result['steps']} tool calls · {result['seconds']}s · "
          f"{result['tokens']['in']}+{result['tokens']['out']} tokens · "
          f"${result['cost_usd']}")
    print("\\n" + result["answer"])


res = run_traced("Which company released the most recent frontier AI model, and when?")
show(res)
"""),

md("""
That dictionary is your trace. Keep it — notebook 02 evaluates exactly this structure,
and the Agents SDK in week 11 gives you the same thing for free.

Note the cost line. Multiply it by the number of users you expect. That number is why
"start at the lowest rung on the ladder" is engineering advice, not philosophy.

---
## Step 8 — Guardrails

Everything so far only *reads*. Now we add a tool that **acts** — and this is where
the rules change. A wrong answer is embarrassing; a wrong action is an incident.

Three guardrails, in order of importance:

1. **Step and budget caps** — already have the first, let's add the second
2. **Argument validation** — never trust what the model generated
3. **A human gate** on anything irreversible
"""),

code("""
DRY_RUN = True          # default to safe. Flip deliberately, never by accident.
SENT = []


def send_email(to: str, subject: str, body: str) -> str:
    \"\"\"Send an email. IRREVERSIBLE -- gated.\"\"\"
    # --- 2. validate the arguments the model invented
    if "@" not in to or "." not in to.split("@")[-1]:
        return f"ERROR: '{to}' is not a valid email address. Nothing was sent."
    if not subject.strip():
        return "ERROR: subject is empty. Nothing was sent."
    if len(body) > 5000:
        return "ERROR: body too long. Nothing was sent."

    # --- 3. human gate
    print("\\n" + "=" * 62)
    print("  APPROVAL REQUIRED - the agent wants to send an email")
    print("=" * 62)
    print(f"  To      : {to}")
    print(f"  Subject : {subject}")
    print(f"  Body    : {body[:400]}")
    print("=" * 62)
    if input("  Approve? [y/N] ").strip().lower() != "y":
        return "DENIED by human. The email was not sent. Do not retry."

    if DRY_RUN:
        SENT.append({"to": to, "subject": subject, "body": body})
        return f"DRY RUN: would have sent to {to}. Nothing actually left the building."
    raise NotImplementedError("Wire your real SMTP/API client here.")


EMAIL_TOOL = {
    "type": "function",
    "function": {
        "name": "send_email",
        "description": (
            "Send an email. THIS IS IRREVERSIBLE and requires human approval. "
            "Only call it when the user has explicitly asked for an email to be sent. "
            "Never call it to 'confirm' or 'notify' on your own initiative."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "to": {"type": "string", "description": "Recipient address."},
                "subject": {"type": "string"},
                "body": {"type": "string"},
            },
            "required": ["to", "subject", "body"],
        },
    },
}

ACTING_TOOLS = ALL_TOOLS + [EMAIL_TOOL]
ACTING_DISPATCH = {**ALL_DISPATCH, "send_email": send_email}
print("email tool armed (dry run)")
"""),

code("""
# Answer 'n' the first time. Watch how the agent handles the refusal --
# a good system prompt makes it report back instead of retrying forever.
res = run_traced(
    "Look up who won the most recent Nobel Prize in Physics, then email a two-line "
    "summary to team@example.com with the subject 'Nobel update'.",
    tools=ACTING_TOOLS, dispatch=ACTING_DISPATCH, max_steps=8,
)
show(res)
"""),

md("""
### A budget cap

`max_steps` stops runaway loops. It does not stop an expensive one — six steps with a
huge context can cost more than twenty cheap ones, because the whole conversation is
re-sent every turn. So cap the spend as well, **inside** the loop:
"""),

code("""
# `run_traced` already takes max_usd and checks it after every model call.
# Set it absurdly low to watch the ceiling actually fire.
try:
    r = run_traced("Summarise the last three major AI model releases.",
                   max_usd=0.00001)
    show(r)
except BudgetExceeded as exc:
    print("STOPPED:", exc)
"""),

md("""
---
## What you built

```
run_traced()          <- the loop            (planning happens here)
  TOOLS / DISPATCH    <- tools               (your functions + JSON schemas)
  messages[]          <- working memory
  NOTES{}             <- long-term memory
  send_email()        <- action, gated
  max_steps, max_usd  <- guardrails
  trace[]             <- observability
```

Every framework in the next three weeks wraps this. When one of them misbehaves you
now know which of these six things to look at.

---
## Exercises

**1. Add a tool.** Anything with an API you already have a key for — GitHub, weather,
your company's internal service. Write the schema, add it to `TOOLS` and `DISPATCH`.
It should take under ten minutes. That is the point.

**2. Break it on purpose.** Change the `search_web` description to just
`"Searches for information"` and re-run step 5's gold question. Count the tool calls
before and after. This is the highest-return debugging lesson in the notebook — a tool
description *is* a prompt.

**3. Remove the stopping condition.** Delete the `STOPPING CONDITION` block from
`SYSTEM` and re-run. Watch the step count climb.

**4. Summarise and drop.** After each tool result, replace the raw observation in
`messages` with a two-line summary, and compare the token counts on a long run.

**5. Give it a bad tool.** Write a tool that raises an exception every time. Does your
system prompt's `FAILURE` rule actually hold, or does the agent invent a result?
"""),
]

out = HERE / "notebooks" / "01_agent_from_scratch.ipynb"
n = write_notebook(out, cells)
print(f"{n} cells -> {out.name}")
