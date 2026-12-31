# Classify deliveries

Route refrigerated packages and flag delays independently.

## Before you start

Use match with one quoted case and a fallback, plus an ordered if chain. Open [the starter](starter/task.py). Keep the prepared function shell unless the task specifically asks you to change its signature. The checks supply sample calls. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

The word `return` sends an answer to the checker. Keep the indentation of the supplied lines. If the result needs two parts, use `return first, second` with your own values.

## Requirements and acceptance

For "cold" choose "chiller", otherwise "shelf". At 60 or more minutes return "late", from 30 through 59 return "watch", otherwise "ok". Return storage and timing together.

### Sample data and expected result

solve("cold", 60) returns ("chiller","late").

## Verify

Open a terminal in `sections/03-collections-control-flow/assignments/017` relative to the development root. Run `uv run --locked python tests/test_017.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in solve with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Try 30 and 60 exactly. Check whether a broad comparison catches both before the more specific branch.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_017.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Add another storage category.
