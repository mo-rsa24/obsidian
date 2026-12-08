# Combined reading: a 400 from creating the agent's session

A combined reading of one idea across three sources, read on 2026-12-01 for step 0b of the PR 111
review in the product validation project (`domains/data_analytics_ai/product_validation`). The
reviewer asked whether `status_code > 400` was meant to let a 400 through when the agent's session
is created. It was not. `_ensure_session` now calls `raise_for_status()` directly. Commit `859954b`
on `pv/0b-raise-on-400`.

The plain readings and comparisons are this reading's own interpretation of the quoted text. Every
error string quoted below comes from a command that ran against a stand-in server, and every ADK
behaviour comes from reading the installed google-adk 2.9.2 source.

## Sources

| Source | Place | What it does | Kept |
|---|---|---|---|
| The review comment, GMorrisXBL on PR 111 | [discussion r4735827894](https://github.com/Dis-Chem/xbl-ml-ai-analytics-platform/pull/111#discussion_r4735827894) | asks the question and proposes `raise_for_status()` | the subject |
| ADK 2.9.2's API server | `google/adk/cli/api_server.py`, `_create_session` and `/run` | the status codes the agent server really sends | kept |
| Our client | `agent_client.py`, `_ensure_session` and `_call_adk_agent` | the check, its docstring, and the session id it uses | home source |

## Idea spine

| # | Idea | State |
|---|---|---|
| 1 | what a 400 from session creation means, and what the client should do with it | tested: 2 cases red before the change, green after |

## The idea

**The passages, as printed.**

> Is `status_code > 400` meant to skip 400 itself? As written, a 400 Bad Request when creating the
> session is treated as success, and the run carries on with a session that doesn't exist. (the comment)

> `except AlreadyExistsError as e: raise HTTPException(status_code=409, detail=f"Session already exists: {session_id}")` (ADK `_create_session`)

> `"""Creates the agent's session for one call. A 400 means the session already exists, which is fine.` (our docstring before the change)

**In plain words.** The client asks the agent server to open a session before each question. The old
check raised only above 400, so a 400 counted as success. The docstring said that was on purpose,
because a 400 meant "already exists". The server never says that with a 400: it uses 409. And our
client makes a new random id for every call, so "already exists" cannot happen anyway.

![HTTP status classes, with where > 400 and raise_for_status() start raising](figures/0b-status-classes.png)

**How they compare.**

- Same: all three agree the session must exist before `/run` is called.
- Differs: our docstring says a 400 means "already exists"; ADK 2.9.2 sends 409 for that.
- Adds: ADK adds that `/run` answers 404 "Session not found" for a session it never made, unless
  `auto_create_session` is on, and `adk api_server` leaves it off.
- Skips: the comment does not say the job path never meets this. A Databricks job runs the agent
  in its own process, where the session is an entry in memory and no status code exists.

## What a 400 did before the change

![one product's call with a 400 on the session POST, before and after](figures/0b-record-400.png)

| Run against a stand-in server | The row's error |
|---|---|
| before | `ADK agent call failed: 404 Client Error: Not Found for url: …/run` |
| after | `ADK agent call failed: 400 Client Error: Bad Request for url: …/sessions/…`, and no `/run` sent |

The product still got an error row before, but it blamed the wrong request.

## The pieces, and who does what

![who does what when one product is judged: our code, ADK, LiteLLM, the model](figures/0b-who-does-what.png)

In plain words, one picture per piece:

![the whole call](figures/simple/00-the-whole-call.png)
![InProcessAgent](figures/simple/01-inprocessagent.png)
![InMemorySessionService](figures/simple/02-inmemorysessionservice.png)
![Runner](figures/simple/03-runner.png)
![root_agent](figures/simple/04-root-agent.png)
![LiteLlm](figures/simple/05-litellm.png)

The detailed versions, with file and line on every step, are in `figures/zoom/`, numbered the same
way. Two things they show that the simple pictures leave out: the system message the model gets is
`system.md` plus a line ADK adds naming the agent, and LiteLLM builds two Databricks clients on every
model call.

## The design, now and after

![the agent call's design now](figures/0b-design-now.png)

![the agent call's design after](figures/0b-design-after.png)

![the change at its one call site](figures/0b-call-sites.png)

## Differences

| Idea | Kind | Source A | Source B | Resolved |
|---|---|---|---|---|
| 1 | they disagree | our docstring: 400 means "already exists" | ADK: 409 means "already exists" | yes, by reading `_create_session`; the docstring now says what is true |
| 1 | different scope | the comment: "the run carries on" | `/run` then fails with 404 | yes, ran it: the run stops one request later, with the wrong cause named |
| 1 | different scope | the comment: the session call | the job path has no HTTP session at all | yes: 0b changes only the local path |

## The proof

From the worktree root with `PROJECT=domains/data_analytics_ai/product_validation`: `make lint`
exit 0; `make test` 376 passed, coverage 77.61% against a 70% floor. The new test runs for prompt v1
and prompt v2, both red before the change and green after.

Not covered anywhere else in the learning tree yet: HTTP 409, `AlreadyExistsError`, ADK's
`auto_create_session`.
