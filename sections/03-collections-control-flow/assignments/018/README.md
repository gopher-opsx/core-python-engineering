# Track rehearsal minutes

Accumulate valid practice time and count completed sessions before the log closes.

## Before you start

Use a for loop, continue, break and two accumulators. Open [the starter](starter/task.py). Keep the prepared function shell unless the task specifically asks you to change its signature. The checks supply sample calls. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

The word `return` sends an answer to the checker. Keep the indentation of the supplied lines. If the result needs two parts, use `return first, second` with your own values.

## Requirements and acceptance

Sum positive minutes and count positive sessions. Ignore zeros. Stop at the first negative entry. Return total minutes and session count. An empty log has two zeros.

### Sample data and expected result

solve([5,0,10,-2,99]) returns (15,2).

## Verify

Open a terminal in `sections/03-collections-control-flow/assignments/018` relative to the development root. Run `uv run --locked python tests/test_018.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in solve with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Inspect both totals after the first positive session. If the next session replaces the sum, check the initialization.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_018.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Report the position of the first negative entry.
