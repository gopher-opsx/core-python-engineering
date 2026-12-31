# Object-Oriented Asset Management System

## Follow the asset, not just the event

```text
events in order     register C -> register B -> borrow C
Register.assets     one record for each code
report              sorted available codes
```

Asset and the driver are prepared. Implement Register.apply and the available-code report. Reject invalid transitions.

Track equipment issued to a studio. Separate asset state from registration and reporting.

## Before you start

Use a dataclass and a registry with its own mapping. The driver supplies events. Open [the starter](starter/task.py). Use the prepared shell and imports. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Register unique codes. Allow checkout of available equipment and return of borrowed equipment only. Reject duplicate registration, unknown operations, invalid transitions and unknown codes with ValueError. Report sorted available codes after all events.

### Sample data and expected result

Register C and B then borrow C. The report is ["B"]. Returning C restores both.

## Verify

Open a terminal in `sections/06-object-oriented-python/project` relative to the development root. Run `uv run --locked python tests/test_project.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in your implementation with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Inspect each asset before and after checkout. Verify the next register starts empty.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_project.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Add a maintenance state and reject loans during repairs.


### Prepared error handling

The starter supplies reject(). Call it on an invalid case to stop the operation with ValueError. You choose the conditions and where to check them. The runner catches the error. The reference spells out the same raise directly with a specific message. Leave exception handling and type annotations as supplied until Section 08.
