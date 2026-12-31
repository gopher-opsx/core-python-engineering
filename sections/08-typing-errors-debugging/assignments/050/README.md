# Repair a summary

Distinguish a missing observation from zero.

## Before you start

Reproduce a failing max on an empty list. Open [the starter](starter/task.py). Use the prepared shell and imports. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Return the highest observed integer or None when empty. Negative numbers remain valid. Supply a regression example where an invented default of zero would give a wrong result. Explain which boundary owns the empty case.

### Sample data and expected result

An empty sensor has no peak. A reading of zero has peak zero.

## Verify

Open a terminal in `sections/08-typing-errors-debugging/assignments/050` relative to the development root. Run `uv run --locked python tests/test_050.py`. This runs the supplied checks against your saved starter. The prepared defect should fail the first run. Capture that failure before editing. If a check fails, read the last error and the input on the assertion line. Pause in your implementation with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Trace the empty input first.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_050.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Write a regression for repeated maxima.


[Back to lesson 050](../../guide-050.md)
