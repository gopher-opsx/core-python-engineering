# Meter calls

Instrument a pricing function without changing its metadata.

## Before you start

Apply functools.wraps and argument unpacking. Open [the starter](starter/task.py). Use the prepared shell and imports. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Return a decorator wrapper that appends the function name to the supplied log on every attempt then forwards all arguments and returns the result.

### Sample data and expected result

Calling fee twice adds two fee entries.

## Verify

Open a terminal in `sections/07-advanced-python/assignments/040` relative to the development root. Run `uv run --locked python tests/test_040.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in your implementation with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Keep the log in the closure.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_040.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Track successful calls separately.
