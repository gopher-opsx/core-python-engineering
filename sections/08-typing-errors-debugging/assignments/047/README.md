# Retry settings

Validate service retry limits at runtime.

## Before you start

Use a Pydantic model with strict fields. Keep the supplied extra-field policy and choose the integer constraints. Open [the starter](starter/task.py). Use the prepared shell and imports. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Accept a dictionary with retries from 0 to 5 inclusive. Reject strings, booleans and extra fields with ValidationError. Return a dictionary.

### Sample data and expected result

2 passes but "2" fails.

## Verify

Open a terminal in `sections/08-typing-errors-debugging/assignments/047` relative to the development root. Run `uv run --locked python tests/test_047.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in your implementation with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Configure extra fields explicitly.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_047.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Add a nested delay policy.


[Back to lesson 047](../../guide-047.md)
