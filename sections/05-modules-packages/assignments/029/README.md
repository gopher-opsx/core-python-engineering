# Find missing tools

Report which requested development tools are absent from a toy installation.

## Before you start

Use set differences and the declared versus installed distinction. Open [the starter](starter/task.py). Use the prepared shell and imports. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Return sorted unique missing names. Ignore installed extras. Treat the inputs as normalized names, not requirement strings.

### Sample data and expected result

solve(["ruff","pytest"],["ruff"]) returns ["pytest"].

## Verify

Open a terminal in `sections/05-modules-packages/assignments/029` relative to the development root. Run `uv run --locked python tests/test_029.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in your implementation with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Check the direction of the difference and try a fully installed list.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_029.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Track mismatched versions in a separate result.
