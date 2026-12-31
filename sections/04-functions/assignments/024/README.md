# Sum the digits on a parcel

Practise a base case and a smaller recursive call for a short nonnegative label number.

## Before you start

Use integer division and remainder with a recursive function. Open [the starter](starter/task.py). Keep the prepared function shell unless the task specifically asks you to change its signature. The checks supply sample calls. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Return the sum of the decimal digits for inputs from 0 through 999999. Use recursion and stop for a single digit. No text conversion is needed.

### Sample data and expected result

solve(507) returns 12. solve(0) returns 0.

## Verify

Open a terminal in `sections/04-functions/assignments/024` relative to the development root. Run `uv run --locked python tests/test_024.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in solve with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Check the next argument. Does it always move toward a single digit?

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_024.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Implement a loop and compare how many calls each approach uses.
