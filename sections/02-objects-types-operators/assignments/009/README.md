# Survey response audit

Identify submitted survey scores without losing a real rating of zero.

## Before you start

Use is not None and bool. The return shape is prepared. Open [the starter](starter/task.py). Keep the prepared function shell unless the task specifically asks you to change its signature. The checks supply sample calls. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

The word `return` sends an answer to the checker. Keep the indentation of the supplied lines. If the result needs two parts, use `return first, second` with your own values.

## Requirements and acceptance

Set submitted when the score is present. Set positive for a nonzero score. Inputs are None or whole numbers from zero through five.

### Sample data and expected result

solve(0) returns (True, False). solve(None) returns (False, False).

## Verify

Open a terminal in `sections/02-objects-types-operators/assignments/009` relative to the development root. Run `uv run --locked python tests/test_009.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in solve with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Inspect the input when submitted and positive differ.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_009.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Predict what a negative score would do outside this input contract.
