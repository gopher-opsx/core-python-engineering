# Preserve a training plan

Make an independent backup before a coach edits the first training day.

## Before you start

Use from copy import deepcopy as shown. The nested edit and return are provided. Open [the starter](starter/task.py). Keep the prepared function shell unless the task specifically asks you to change its signature. The checks supply sample calls. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Replace the backup placeholder so later changes inside either day's list cannot affect the backup. Keep the supplied change to the live plan.

### Sample data and expected result

For [["run"], ["swim"]] expect the original two days in the returned backup and "stretch" added only to the live first day.

## Verify

Open a terminal in `sections/02-objects-types-operators/assignments/011` relative to the development root. Run `uv run --locked python tests/test_011.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in solve with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Inspect whether backup and plan share their first row.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_011.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Try a repeated row object in two positions and inspect the copy.
