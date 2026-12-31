# Find a rate

Preserve zero when a rate may be missing.

## Before you start

Use a type alias, dict annotations and unions. Open [the starter](starter/task.py). Use the prepared shell and imports. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Define Rates as a string to integer mapping alias. Annotate solve with Rates and str inputs and int or None result. Return None only for absent keys. Accept surrounding spaces and mixed case in requests. The catalogue uses uppercase keys. Check the normalized key without changing the catalogue.

### Sample data and expected result

Free has rate zero. Unknown has no rate.

## Verify

Open a terminal in `sections/08-typing-errors-debugging/assignments/045` relative to the development root. Run `uv run --locked python tests/test_045.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in your implementation with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Normalize the request before deciding whether a stored value is absent.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_045.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Add a typed formatter.


[Back to lesson 045](../../guide-045.md)
