# Schedule a task board

Let a caller choose how to order task names using a scoring function.

## Before you start

Use sorted and the supplied callback. Callable annotations are prepared. Open [the starter](starter/task.py). Keep the prepared function shell unless the task specifically asks you to change its signature. The checks supply sample calls. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Return a fresh list ordered by ascending score. Keep original order for ties. Do not mutate names or assume a particular score rule.

### Sample data and expected result

solve(["clean","pay","log"], len) returns ["pay","log","clean"].

## Verify

Open a terminal in `sections/04-functions/assignments/023` relative to the development root. Run `uv run --locked python tests/test_023.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in solve with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Inspect scores for tied names. Don't add an alphabetical tiebreaker.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_023.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Try a callback that scores the number of spaces in a title.
