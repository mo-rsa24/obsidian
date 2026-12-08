# Job flow failures: how a green pipeline loses or misleads

Six ways a data pipeline with passing tests can still do the wrong thing, found in the product validation jobs. Each has the picture, the rule to remember, and the question that finds it elsewhere. "Reproduced" means a script with a faked model, tables and Sales Layer showed it; nothing was tried on Databricks.

## 1. The next step reads one attempt's file instead of what was saved (reproduced)

```mermaid
flowchart LR
  A["attempt 1<br/>saves 20 fails, then stops"] --> T[("results table<br/>20 fails")]
  B["repair<br/>judges the other 5"] --> F["results.csv<br/>5 rows"]
  B --> T
  F --> P["publish reads the file"] --> Q[("review queue<br/>0 fails")]
```

**Rule:** a step that follows a resumable step reads the durable store, never the last attempt's scratch output.
**Ask:** if this task is repaired halfway, what does the next task read?

## 2. A rule meant for a whole run is applied to each slice of it (reproduced)

```mermaid
flowchart LR
  S["101 products<br/>in groups of 10"] --> G["last group: 1 product,<br/>it errors"] --> E["'every product errored'<br/>exit 1"] --> X["run fails at 1% errors,<br/>limit 5%"]
```

**Rule:** decide pass or fail once, over everything, at the outer layer. A function called in a loop reports; it does not decide for the job.
**Ask:** what does this exit code mean when the input has one row?

## 3. The queue holds history, not the current state (reproduced)

```mermaid
flowchart LR
  M["Monday: fail<br/>not yet sent"] --> Q["pending: unsent fails"]
  T["Tuesday: fixed, pass"] -.->|"not looked at"| Q
  Q --> S["Sales Layer gets<br/>Monday's fail"]
```

**Rule:** take the newest result per product first, then filter.
**Ask:** can something newer make this queued item wrong?

## 4. A step succeeds when all its work failed (reproduced)

```mermaid
flowchart LR
  K["wrong key"] --> R["3 sends, 3 fail"] --> X["exit 0<br/>job green, no email"]
```

**Rule:** a step's exit code reflects its outcomes. Stop at once on a failure that cannot succeed on retry, such as a refused key.
**Ask:** what is the exit code if every item fails?

## 5. The producer never writes a field the consumer requires (field confirmed by reading)

```mermaid
flowchart LR
  R["read back picks<br/>no reason_code"] --> H[("review_history")] --> C["curation requires<br/>reason_code"] --> N["every pick set aside,<br/>job green"]
```

**Rule:** test one step's real output as the next step's input.
**Ask:** which test feeds this consumer a row the producer actually built?

## 6. The evaluation passes a model that never looks (reviewer ran it, not repeated)

```mermaid
flowchart LR
  B["model that answers<br/>'match' to everything"] --> G["quality gate on one set"] --> P["accuracy 1.0, passes"]
```

**Rule:** a deliberately broken model must fail the evaluation.
**Ask:** what does this metric score for a constant answer?

## One more to confirm against real data

An image delivery that replaces one photo may mark the whole product deleted, or erase its other photos. It depends on whether a delivery is a full snapshot or only the changed rows.
