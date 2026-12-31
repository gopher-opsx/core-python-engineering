# Temporary mode

Restore an application setting after a scoped override.

## Before you start

Use contextmanager with try and finally. Open [the starter](starter/task.py). Use the prepared shell and imports. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Override the existing mode key during the block. Restore its previous value on normal or exceptional exit and propagate failures.

### Sample data and expected result

live becomes test inside the block then live again.

## Verify

Open a terminal in `sections/07-advanced-python/assignments/041` relative to the development root. Run `uv run --locked python tests/test_041.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in your implementation with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Save the old value locally per entry.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_041.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Handle initially absent keys.
