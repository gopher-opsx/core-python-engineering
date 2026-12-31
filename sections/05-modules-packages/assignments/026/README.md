# Share a conversion module

Use an imported module to round a delivery estimate up to a whole day.

## Before you start

Import math and call a qualified name. Open [the starter](starter/task.py). Use the prepared shell and imports. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Return the smallest whole number of days covering nonnegative hours. Use math.ceil and a 24-hour day.

### Sample data and expected result

solve(25) returns 2 and solve(0) returns 0.

## Verify

Open a terminal in `sections/05-modules-packages/assignments/026` relative to the development root. Run `uv run --locked python tests/test_026.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in your implementation with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Pause on the return and compare division with rounding.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_026.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Compare an alias for math with the original module.
