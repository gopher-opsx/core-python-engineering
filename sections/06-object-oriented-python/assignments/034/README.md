# Chain label modifiers

Use cooperative methods to assemble a dispatch label.

## Before you start

Inheritance, super and method lookup. Open [the starter](starter/task.py). Use the prepared shell and imports. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Implement Express and Insured so each extends the next result with a space and its own lowercase name. Define Shipment with Express before Insured. Reuse Label.render.

### Sample data and expected result

solve() returns "box insured express".

## Verify

Open a terminal in `sections/06-object-oriented-python/assignments/034` relative to the development root. Run `uv run --locked python tests/test_034.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in your implementation with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Compare method entry order and return order.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_034.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Reverse the base order in a personal copy.
