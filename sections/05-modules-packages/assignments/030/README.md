# Separate a fare calculation

Build a shuttle quote from a text distance and a configured unit rate.

## Before you start

Use a small helper module and a thin adapter. Open [the starter](starter/task.py). Use the prepared shell and imports. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Complete pricing.py to multiply nonnegative integer distance by rate. In solve convert distance text, call charge and return a label. Keep calculations out of printing.

### Sample data and expected result

solve("12",3) returns "Fare 36".

## Verify

Open a terminal in `sections/05-modules-packages/assignments/030` relative to the development root. Run `uv run --locked python tests/test_030.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in your implementation with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Inspect the type passed to charge and check zero distance.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_030.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Validate negative distances in the helper.
