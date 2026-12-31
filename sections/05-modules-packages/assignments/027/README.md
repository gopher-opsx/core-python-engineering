# Expose a season lookup

Create a public package interface for a small festival planner.

## Before you start

Use a regular package and explicit relative imports. Open [the starter](starter/task.py). Use the prepared shell and imports. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Beside task.py the supplied festival package contains dates.py. Re-export season in its initializer and call it via the package from solve. Return summer for June through August and other for remaining valid months.

### Sample data and expected result

solve(7) returns "summer". solve(9) returns "other".

## Verify

Open a terminal in `sections/05-modules-packages/assignments/027` relative to the development root. Run `uv run --locked python tests/test_027.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in your implementation with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Check which name is visible on the package after initialization.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_027.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Declare a one-name __all__ and test explicit access.
