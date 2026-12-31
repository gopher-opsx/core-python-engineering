# Calculate unused capacity

Write a reusable helper that callers can use in another calculation.

## Before you start

Use two parameters and an explicit return. Open [the starter](starter/task.py). Keep the prepared function shell unless the task specifically asks you to change its signature. The checks supply sample calls. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Complete solve(capacity, used) for nonnegative counts. Return the remaining count, floored at zero if usage exceeds capacity. Do not print inside solve.

### Sample data and expected result

solve(12, 5) returns 7. solve(4, 6) returns 0.

## Verify

Open a terminal in `sections/04-functions/assignments/020` relative to the development root. Run `uv run --locked python tests/test_020.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in solve with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Pause on a return. If the caller sees None, check whether every path supplies a number.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_020.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Compare an early return with max.
