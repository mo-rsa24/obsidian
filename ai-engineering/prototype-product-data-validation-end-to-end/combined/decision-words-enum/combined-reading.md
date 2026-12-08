# Decision words as one StrEnum

A word typed in many places can be mistyped in any of them, and a mistyped comparison gives `False` without an error.

```mermaid
flowchart LR
  E["DecisionLabel<br/>pass, warning, review, fail"] --> L["lists and run counts"]
  E --> S["SQL filter: review, fail"]
  E --> W["review workbook dropdown"]
  E --> C["comparisons in code"]
```

## The name, taken apart

- **Str**: each member is a string, so `DecisionLabel.FAIL == "fail"` is true and a CSV or Delta table receives `fail`.
- **Enum**: a fixed set of named values, so `DecisionLabel.FIAL` raises `AttributeError` where the line runs.

```python
from enum import StrEnum

class DecisionLabel(StrEnum):
    PASS = "pass"
    WARNING = "warning"
    REVIEW = "review"
    FAIL = "fail"

DecisionLabel.FAIL == "fail"        # True
"fail" == "fial"                    # False, silently
DecisionLabel.FIAL                  # AttributeError
list(DecisionLabel)                 # all four, in the order written
```

## Where it can still go wrong

A typo inside quotes is still silent, so the protection holds only where the code uses the member. `StrEnum` needs Python 3.11 or later.

## Where it lives

`domains/data_analytics_ai/product_validation/src/product_validation/decision_label.py`, commit `3880403` on `pv/0g-decision-enum`. It is a module that imports only `enum`, so any module can use it without an import cycle.
