# Combined reading: a model reply that is incomplete or the wrong shape

A combined reading of one idea across three sources, read on 2026-12-02 for step 0c of the PR 111
review in the product validation project (`domains/data_analytics_ai/product_validation`). The
reviewer pointed out that a reply with no `images` list passes the product with no photo judged, and
that a `not_visible` that is text prints as one letter per word. Both are fixed, and the product the
model could not judge is now kept apart from the product it did judge. Commits `ad700dc` and
`a48e6a5` on `pv/0c-images-list`, not pushed.

The plain readings and comparisons are this reading's own interpretation of the quoted text. Every
output quoted below comes from running both versions of the code on the same reply.

## Sources

| Source | Place | What it does | Kept |
|---|---|---|---|
| The review comment, GMorrisXBL on PR 111 | [discussion r4735827885](https://github.com/Dis-Chem/xbl-ml-ai-analytics-platform/pull/111#discussion_r4735827885) | asks for a missing `images` list to be a parse error, one entry per photo, and `not_visible` a list of text | the subject |
| AI Engineering, Huyen | [p.206](http://127.0.0.1:8765/ai-engineering/ai-engineering.pdf#page=206), [p.208](http://127.0.0.1:8765/ai-engineering/ai-engineering.pdf#page=208), [p.860](http://127.0.0.1:8765/ai-engineering/ai-engineering.pdf#page=860) | what a structured output does and does not guarantee, and when a retry is worth it | kept |
| Our code and pydantic 2.13.5 | `agent_client.py` `VerdictReply`, `decision.py` `route_not_judged` | the check, and where a failure goes | home source |

## Idea spine

| # | Idea | State |
|---|---|---|
| 1 | a reply is only usable if it names every photo and has the right types | tested: 12 replies, 5 fixed, 5 unchanged, 2 stricter than asked |
| 2 | a model failure is not a verdict, so it should not be a reviewer's decision | built as a type split; the decision word is the next step (R4) |

## The idea

**The passages, as printed.**

> What should happen when the model's reply has no `images` list? At the moment `parsed.get("images", [])` turns a missing list into `[]`, so `decision.py:116` flags no images, and the product can pass without its per-image identity ever being judged. (the comment)

> Note that an API's JSON mode typically guarantees only that the outputs are valid JSON, not the content of the JSON objects. (AI Engineering, p.208)

> Many failures can be mitigated by simple retry logic. (AI Engineering, p.860)

**In plain words.** The model is asked for a small JSON answer. Valid JSON is not the same as a
useful answer: the old parser accepted a reply with no photo answers at all, because every missing
part had a quiet default. The fix is to say exactly what a good reply looks like and refuse the rest.
The book's point on p.208 is the same: the format is guaranteed, the content is not, so the content
must be checked. Its point on p.860 is what comes next: a refused reply is worth asking again.
That retry is a later step (R3), and it needs the clear one-line error this step now produces.

![the reviewer's comment, where it is addressed in the code, and the same reply before and after](figures/gavin-comment.png)

**How they compare.**

- Same: all three agree that a reply must be checked on its content, not only on being valid JSON.
- Differs: the comment's snippet checks by hand with `isinstance`; we use a pydantic model, which the comment offers as the alternative. It gives named, field-level errors, which a retry can send back.
- Adds: the comment asks for the missing-list case and the text case. Running the old code showed two more leaks: a reply that answers only some photos passed too, and a number inside `not_visible` stopped the whole batch.
- Skips: the comment does not say what should happen to the product afterwards. A failure used to land as a reviewer's `review`, which tells a person the model was unsure when the model had not answered.

## What the old and new code did with the same reply

![twelve replies through the real decision, before and after](figures/error-diff.png)

| Reply (2 photos sent) | Before | After |
|---|---|---|
| photo 1 answered, photo 2 missing | pass | `photos not judged: [2] (expected one answer each for photos 1 to 2)` |
| no `images` key | pass | `images: Field required` |
| `not_visible` is text | review, "v, o, l, u, m, e not visible" | `description.not_visible: Input should be a valid list (got 'volume')` |
| `not_visible` holds a number | the whole batch stops (TypeError) | `description.not_visible[0]: Input should be a valid string (got 100)` |

Two rows are stricter than the comment asked: `"reason": null` and `"not_visible": null` now
reject a reply that used to pass. That was left as it is, and it is the one open point: if the model
sends null often, those products go to the review path for a harmless gap. The count on QAA (R1 in
the plan) is what would show it.

## The design, now and after

![three kinds of outcome: the data is wrong, the model step failed, the model answered](figures/three-kinds.png)

A product ends in one of three situations. The data can be wrong, with no model needed (a hard
block fails it). The model step can fail, so there is no usable answer. Or the model can answer, and
its verdict can still be bad news. `decide()` combines them in a fixed order: a hard block wins, then
a product the model could not judge, then the verdicts, then warnings, then pass.

![which type holds what: pydantic at the one door, dataclasses behind it, Decision on the reviewer's side](figures/model-graph.png)

Pydantic stands at one door, where the model's reply comes in, because that is untrusted input.
`Judged` and `NotJudged` are plain frozen dataclasses behind that door: our own code builds them from
data that has already passed, so a second check would add cost and no safety.

![where a model failure goes now, and where it should go](figures/model-vs-reviewer.png)

Today a model failure is a `review`, so it reaches the review queue and the Sales Layer's
`prod_aidecision`. The next step (R4 in the plan) gives it its own decision word, `not_judged`, which
neither of those selects.

## The diff

![agent_client.py](figures/diff-agent-client.png)
![decision.py](figures/diff-decision.png)
![the tests](figures/diff-tests.png)
![pyproject.toml](figures/diff-pyproject.png)

## Differences

| Idea | Kind | Source A | Source B | Resolved |
|---|---|---|---|---|
| 1 | different method | the comment: hand checks with `isinstance` | pydantic strict model | yes: pydantic, which the comment offers; one door for the reply |
| 1 | different scope | the comment: two leaks | running the old code: four leaks | yes: all four are tested |
| 2 | different scope | the comment: a parse error | a parse error becoming a `review` | no: the decision word is R4, after the enum step (0g) |
| 1 | different strictness | the comment: `not_visible` a list | pydantic: null also rejected | no: open, see the null point above |

## The proof

From the worktree root with `PROJECT=domains/data_analytics_ai/product_validation`: `make lint`
exit 0; `make test` 389 passed, coverage 77.93% against a 70% floor. The first commit alone passes
386 tests, so the second can be dropped without losing the fix to the comment.

Not covered anywhere else in the learning tree yet: pydantic strict mode, a model validator that
reads the validation context, and why `ValidationError` is a `ValueError`.
