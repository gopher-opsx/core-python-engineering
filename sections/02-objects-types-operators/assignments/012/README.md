# Meter import

Read a UTF-8 meter value and add the numeric units to the previous reading.

## Before you start

Use decode, int and addition. The bytes literal is supplied. Open [the starter](starter/task.py). Keep the prepared function shell unless the task specifically asks you to change its signature. The checks supply sample calls. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

The payload contains a valid decimal integer written as UTF-8 text. Return an integer total. Handle a leading zero and a negative correction.

### Sample data and expected result

solve(b"007", 10) returns 17. solve(b"-2", 5) returns 3.

## Verify

Open a terminal in `sections/02-objects-types-operators/assignments/012` relative to the development root. Run `uv run --locked python tests/test_012.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in solve with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Inspect the type after decoding. Can a string be added to the previous integer?

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_012.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Predict the exception for the word seven.
