# Independent packing lists

Model a trip with a separate collection for each traveler.

## Before you start

Dataclasses, field factories and append. Open [the starter](starter/task.py). Use the prepared shell and imports. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Complete Trip with a name and independent empty items list. Adding a hat to the first trip must leave the second untouched.

### Sample data and expected result

solve("Sam") returns (["hat"], []).

## Verify

Open a terminal in `sections/06-object-oriented-python/assignments/036` relative to the development root. Run `uv run --locked python tests/test_036.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in your implementation with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Check list identity even before the first edit.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_036.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Add an optional destination with a default.
