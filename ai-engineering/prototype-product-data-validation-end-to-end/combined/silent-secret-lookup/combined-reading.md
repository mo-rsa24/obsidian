# A swallowed error that looks like success

```mermaid
flowchart LR
  I["module imported"] --> D{"on Databricks?"}
  D -->|"no"| N["do not look"]
  D -->|"yes"| S["read the secret"]
  S -->|"error"| W["warn with scope, key and error<br/>carry on without a key"]
```

**Swallowed**: `except Exception: return ""` turns every cause (wrong name, no permission, no platform) into the same empty value with nothing printed.

**At import**: code at module level runs when anything imports the module, so raising there stops callers that never needed the value.

**Rule:** if an error is caught, say what failed, where and why. Raise it only where the caller needs the thing.

**Ask:** what does this look like in the log when the name is wrong?
