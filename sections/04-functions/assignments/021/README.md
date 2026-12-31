# Booking interface

Design an unambiguous function call for booking tables.

## Before you start

Use the slash, bare star and an integer default. The test harness checks rejected calls for you. Open [the starter](starter/task.py). Keep the prepared function shell unless the task specifically asks you to change its signature. The checks supply sample calls. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Change the supplied signature so tables is positional-only and seats is keyword-only with default 4. Return the product. Keep the function name solve.

### Sample data and expected result

solve(3) returns 12. solve(3, seats=2) returns 6. Reject solve(3, 2) and solve(tables=3).

## Verify

Open a terminal in `sections/04-functions/assignments/021` relative to the development root. Run `uv run --locked python tests/test_021.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in solve with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Check where the star appears relative to seats. Defaults alone do not restrict call style.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_021.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Add a required keyword-only label after the optional field.
