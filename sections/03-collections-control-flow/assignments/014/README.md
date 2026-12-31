# Relay results

Separate the first and final runners from the supporting team using extended unpacking.

## Before you start

Use the supplied tuple of at least two names. Open [the starter](starter/task.py). Keep the prepared function shell unless the task specifically asks you to change its signature. The checks supply sample calls. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

The word `return` sends an answer to the checker. Keep the indentation of the supplied lines. If the result needs two parts, use `return first, second` with your own values.

## Requirements and acceptance

Return a pair containing a label in the form first to last and the list of middle runners. Preserve order including repeated names.

### Sample data and expected result

solve(("Jo", "Sam", "Li")) returns ("Jo to Li", ["Sam"]). A two-person relay has an empty middle list.

## Verify

Open a terminal in `sections/03-collections-control-flow/assignments/014` relative to the development root. Run `uv run --locked python tests/test_014.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in solve with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Inspect the type of the starred target and its length.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_014.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Build a one-item tuple and explain why it cannot fill both endpoints.
