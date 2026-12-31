# Build a savings rule

Give two teams independent goal checks without any global variable.

## Before you start

Use a nested function and return the function itself. Open [the starter](starter/task.py). Keep the prepared function shell unless the task specifically asks you to change its signature. The checks supply sample calls. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Complete solve(goal) to return a callable. Given a balance it must return True at or above that goal. Later calls to solve must not change earlier rules.

### Sample data and expected result

With small = solve(50) and big = solve(80), small(60) is True and big(60) is False.

## Verify

Open a terminal in `sections/04-functions/assignments/022` relative to the development root. Run `uv run --locked python tests/test_022.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in solve with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Check the captured goal inside each call. Did you return the function or call it too early?

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_022.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Build a rule that also tracks a minimum deposit.
