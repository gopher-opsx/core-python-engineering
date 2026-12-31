# Dispatch window

Decide whether a parcel can leave the depot under the evening cutoff.

## Before you start

Use a chained comparison and Boolean grouping. Open [the starter](starter/task.py). Keep the prepared function shell unless the task specifically asks you to change its signature. The checks supply sample calls. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Accept hours from 8 inclusive to 18 exclusive. Dispatch requires either payment or an account plus a valid hour in both cases. Inputs are integer hours and Boolean flags.

### Sample data and expected result

solve(18, False, True) returns False. solve(8, True, False) returns True.

## Verify

Open a terminal in `sections/02-objects-types-operators/assignments/010` relative to the development root. Run `uv run --locked python tests/test_010.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in solve with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Try a closed depot with an account. Can either exception bypass the clock?

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_010.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Include a separate holiday closure flag.
