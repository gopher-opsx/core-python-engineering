# Route keys

Represent a directed route in a fare lookup.

## Before you start

Use immutable string fields and frozen dataclasses. Open [the starter](starter/task.py). Use the prepared shell and imports. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Return a hashable value object with origin and destination attributes. Equal ordered pairs must match and display as A->B.

### Sample data and expected result

A to B differs from B to A.

## Verify

Open a terminal in `sections/07-advanced-python/assignments/042` relative to the development root. Run `uv run --locked python tests/test_042.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in your implementation with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Let the dataclass generate equality and hashing.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_042.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Reject empty codes.
