# Quiet on import

Write a welcome command that another tool can load silently.

## Before you start

Use a main guard and a returned exit status. Open [the starter](starter/task.py). Use the prepared shell and imports. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Implement solve with no arguments. Print Welcome and return zero. Run it only for direct execution using SystemExit. Importing or loading through run_path must be silent.

### Sample data and expected result

From the student root run `uv run --locked python sections/05-modules-packages/assignments/028/starter/task.py` after implementation. Expect Welcome and exit code zero.

## Verify

Open a terminal in `sections/05-modules-packages/assignments/028` relative to the development root. Run `uv run --locked python tests/test_028.py`. This runs the supplied checks against your saved starter. A failed assertion is expected before implementation. If a check fails, read the last error and the input on the assertion line. Pause in your implementation with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Inspect __name__ under a direct run and under the test loader.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_028.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Add a reusable greeting function.
