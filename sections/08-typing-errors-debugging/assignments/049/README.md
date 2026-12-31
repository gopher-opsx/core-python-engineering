# Inspect a refund

Use a conditional breakpoint to find an invalid credit.

## Before you start

Inspect each amount before applying it. Open [the starter](starter/task.py). Use the prepared shell and imports. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

The starter adds every refund including negative amounts. Stop on amount below zero. Record the balance before and after the first bad update. Change the loop to add positive amounts only. Give a second test with a valid credit after a rejected one.

### Sample data and expected result

10 with 3 and -2 ends at 13.

## Verify

Open a terminal in `sections/08-typing-errors-debugging/assignments/049` relative to the development root. Run `uv run --locked python tests/test_049.py`. This runs the supplied checks against your saved starter. The prepared defect should fail the first run. Capture that failure before editing. If a check fails, read the last error and the input on the assertion line. Pause in your implementation with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Watch balance and amount together.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_049.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Record how many were skipped.


[Back to lesson 049](../../guide-049.md)
