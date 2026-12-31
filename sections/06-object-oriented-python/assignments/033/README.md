# Seat reservation

Protect a seat count against invalid updates.

## Before you start

Use properties and the supplied ValueError pattern. Open [the starter](starter/task.py). Use the prepared shell and imports. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Create a seats property for Booking that accepts positive integers only within the supplied integer inputs. Use it during initialization. Raise ValueError for zero or negative values and retain the previous state on failure.

### Sample data and expected result

solve(3, 5) returns 5. Assigning 0 is rejected.

## Verify

Open a terminal in `sections/06-object-oriented-python/assignments/033` relative to the development root. Run `uv run --locked python tests/test_033.py`. This runs the supplied checks against your saved starter. A failed assertion is expected before implementation. If a check fails, read the last error and the input on the assertion line. Pause in your implementation with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Inspect the stored value before the failing assignment.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_033.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Add a computed price property.


### Prepared error handling

The starter supplies reject(). Call it on an invalid case to stop the operation with ValueError. You choose the conditions and where to check them. The runner catches the error. The reference spells out the same raise directly with a specific message. Leave exception handling and type annotations as supplied until Section 08.
