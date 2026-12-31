# Workshop kit audit

Compare expected tool labels with repeated scanner readings.

## Before you start

Use set conversion, difference and sorted. Open [the starter](starter/task.py). Keep the prepared function shell unless the task specifically asks you to change its signature. The checks supply sample calls. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

The word `return` sends an answer to the checker. Keep the indentation of the supplied lines. If the result needs two parts, use `return first, second` with your own values.

## Requirements and acceptance

Return a pair of sorted lists. The first contains missing labels and the second contains unexpected labels. Ignore duplicate scans.

### Sample data and expected result

solve(["pen","pad"], ["pen","pen","bag"]) returns (["pad"], ["bag"]).

## Verify

Open a terminal in `sections/03-collections-control-flow/assignments/016` relative to the development root. Run `uv run --locked python tests/test_016.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in solve with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Check the two differences separately before sorting. Is their direction correct?

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_016.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Freeze a required kit as a frozenset and compare two kits.
