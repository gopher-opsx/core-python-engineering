# Queue tickets

Issue consecutive ticket numbers on demand.

## Before you start

Use iterator methods and integer comparisons. Open [the starter](starter/task.py). Use the prepared shell and imports. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Return a self-iterating cursor from start through end inclusive. Stay exhausted when empty.

### Sample data and expected result

4 to 5 issues 4 then 5.

## Verify

Open a terminal in `sections/07-advanced-python/assignments/038` relative to the development root. Run `uv run --locked python tests/test_038.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in your implementation with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Keep the next unused number.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_038.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Support configurable steps.
