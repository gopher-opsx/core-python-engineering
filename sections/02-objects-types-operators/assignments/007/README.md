# Packing laboratory samples

Allocate tubes to complete racks and report the leftover count. Practise integer division and remainder.

## Before you start

Use // for whole groups and % for the remainder. The paired return is provided. Open [the starter](starter/task.py). Keep the prepared function shell unless the task specifically asks you to change its signature. The checks supply sample calls. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

The word `return` sends an answer to the checker. Keep the indentation of the supplied lines. If the result needs two parts, use `return first, second` with your own values.

## Requirements and acceptance

Given a nonnegative tube count and positive rack size, set full and spare. Leave inputs alone. Keep a partially filled rack out of full.

### Sample data and expected result

solve(23, 5) returns (4, 3). Ten tubes in racks of five leave zero.

## Verify

Open a terminal in `sections/02-objects-types-operators/assignments/007` relative to the development root. Run `uv run --locked python tests/test_007.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in solve with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Check whether full times size plus spare recovers the input.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_007.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Calculate how many racks to bring including one for leftovers.
