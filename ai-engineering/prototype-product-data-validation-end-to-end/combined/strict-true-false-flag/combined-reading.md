# Combined reading: a strict parser for a true or false flag

A combined reading of one idea across four sources, read on 2026-12-01 for step 0a of the PR 111
review in the product validation project (`domains/data_analytics_ai/product_validation`). The
reviewer asked whether `--tables ture` should fail rather than quietly mean False. It now fails:
one `parse_bool` is the argparse `type=` of all three true or false job parameters, and a value
other than `true` or `false` stops the step with exit 2 and names the value. Commit `e97b38e` on
`pv/0a-strict-bool`.

The plain readings and comparisons are the reading's own interpretation of the quoted text. Every
output quoted below comes from a command that ran, in the worktree or in a scratch folder, on
Python 3.13.

## Sources

| Source | Place | What it does | Kept |
|---|---|---|---|
| The review comment, GMorrisXBL on PR 111 | [discussion r4735827937](https://github.com/Dis-Chem/xbl-ml-ai-analytics-platform/pull/111#discussion_r4735827937) | asks the question and proposes `parse_bool` | the subject |
| Python's argparse documentation | [the `type` section](https://docs.python.org/3/library/argparse.html#type) | which errors argparse catches, when `type=` runs on a default, why `type=bool` is a trap | kept |
| The archived argparse plan | [05-argparse-subcommands](../../../../../goal-setting/learning/ai-engineering/prototype-product-data-validation-end-to-end/plans/archived/05-argparse-subcommands.md#description) | `--image-type aplus` rejected by `choices=` with exit 2 | kept |
| The databricks starter page, step 5 | [the validate step and the agent server](../../../../../goal-setting/learning/ai-engineering/databricks-production-deployment/sources/starter-pack/07b-the-validate-step-and-the-agent-server.md#step-5-see-the-two-ways-it-stops) | a missing flag exits 2 before anything is read or sent | home source |

## Idea spine

| # | Idea | State |
|---|---|---|
| 1 | a strict parser for a true or false flag | tested: 17 cases red before the change (16 failed, 1 passed), green after |

## The idea

**The passages, as printed.**

> If the function raises ArgumentTypeError, TypeError, or ValueError, the exception is caught and a
> nicely formatted error message is displayed. … If the type keyword is used with the default
> keyword, the type converter is only applied if the default is a string. … The bool() function is
> not recommended as a type converter. (argparse docs, `type`)

> `pv validate S01 --image-type aplus`  invalid choice: 'aplus'  2 (archived argparse plan)

> argparse prints a usage line naming the missing flag and exits with code 2, before anything is
> read or sent. (starter page, step 5)

**In plain words.** argparse hands the text after a flag to the `type=` function. Whatever that
function returns becomes the value; if it raises one of three errors, argparse prints a usage error
and exits with code 2 before the step does any work. A function that answers only "is this the text
true?" can never raise, so every typo becomes False.

**How they compare.**

- Same: all four agree a bad value should end the run with code 2, before any work.
- Differs: argparse accepts three error kinds. `ArgumentTypeError` keeps the function's own message
  (`expected true or false, not 'ture'`); `ValueError` is reworded to `invalid parse_bool value: 'ture'`.
- Adds: the docs add that `type=` runs on a default only when the default is text, so
  `default=False` and `default="false"` are both safe. The archived plan adds `choices=`, which is
  case-sensitive and so rejects `TRUE`.
- Skips: the comment's code leaves out `--confirm`, which guards a live write to Sales Layer. The docs
  point at `store_true`, which the job YAML cannot use because it passes `tables: "true"` as a value.

## What the typo did before the change

![--tables ture through jobs.py:38 to False, and what each daily step did with False](figures/0a-flow-ture.png)

| Step | With `tables = False` | Exit |
|---|---|---|
| `pv-build-input`, daily | skips the tables branch, then blames the missing `--sources_path` | 2, with the wrong cause named (ran) |
| `pv-validate` | writes `results.csv` only, no Delta rows | 0 (read from code) |
| `pv-publish` | writes the CSVs only, not the `review_queue` and `run_metrics` tables | 0 (read from code) |

![one sync job run with request_reviews = "yes" became a dry run](figures/0a-record-request-reviews.png)

## The design, now and after

![the three flags, their parsers, call sites and the job YAML, now](figures/0a-design-now.png)

![the same design after: one parse_bool in workflows.py](figures/0a-design-after.png)

![every call site, now and after](figures/0a-call-sites.png)

`parse_bool` lives in `workflows.py` because `jobs.py` already imports `workflows`. Put in `jobs.py`,
it could not be used from `workflows.py` without a circular import.

## A circular import, shown

![a circular import before and after, with code, the run's output, and why](figures/0a-circular-import.png)

Python runs a module top to bottom. When `jobs.py` line 1 imports `workflows`, `jobs` is registered
but paused at line 1. If `workflows.py` then asks `jobs` for `parse_bool`, defined on line 4, it finds
a partially initialized module and raises `ImportError` (exit 1). With `parse_bool` in
`workflows.py`, imports point one way and the run gives `tables = True`, exit 0.

## Differences

| Idea | Kind | Source A | Source B | Resolved |
|---|---|---|---|---|
| 1 | different error kind | docs: three errors caught | comment: `ArgumentTypeError` | yes, ran both: only `ArgumentTypeError` keeps the message |
| 1 | different scope | comment: `--tables` and `--request_reviews` | code: `--confirm` compared by hand too | yes, `--confirm` included |
| 1 | different assumption | docs: prefer `store_true` | job YAML passes `tables: "true"` as a value | yes, a value-taking parser stays |
| 1 | data, not a flag | comment: raise or count as False at `workflows.py:1163` | owner's decision | counted as False, said in `_is_test`'s docstring |

## The proof

From the worktree root with `PROJECT=domains/data_analytics_ai/product_validation`: `make lint`
exit 0; `make test` 391 passed, coverage 77.77% against a 70% floor. Each of
`--tables ture`, `--request_reviews yes` and `--confirm ture` exits 2 and names the value.

Not covered anywhere else in the learning tree yet: `ArgumentTypeError`, a circular import as its own
topic, and failing fast on bad input.
