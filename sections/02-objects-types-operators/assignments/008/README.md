# Library labels

Produce a compact label for a regional archive using a slice and an f-string.

## Before you start

Use text slices, upper and formatted strings. Open [the starter](starter/task.py). Keep the prepared function shell unless the task specifically asks you to change its signature. The checks supply sample calls. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

The input always has three letters, a slash and four digits. Return the uppercase letters, a dash and the last two digits. Keep leading zeros.

### Sample data and expected result

solve("art/1903") returns "ART-03".

## Verify

Open a terminal in `sections/02-objects-types-operators/assignments/008` relative to the development root. Run `uv run --locked python tests/test_008.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in solve with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Inspect the pieces before joining. Is the slash inside the first slice?

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_008.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Make a second label with the full year.
