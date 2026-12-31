# Extensible Data Processing Pipeline

## Choose the order before reading the rows

```text
rows = [" tea ", " "]
names = ["strip", "nonempty", "upper"]
           |            |          |
           trim         keep       upper
```

Complete registration, duplicate checks, lazy filtering and conversion. Use the caller's stage order and reject unknown names.

Build reusable text processing stages with a registry and lazy iteration.

## Before you start

Combine generators, decorators and functions. Open [the starter](starter/task.py). Use the prepared shell and imports. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Register stage functions by unique name with a decorator. Chain strip, upper and nonempty in caller order. Reject duplicate registrations and unknown names with ValueError. Return a list only at the reporting boundary.

### Sample data and expected result

Apply strip, nonempty and upper to spaced tea and a blank to get ["TEA"].

## Verify

Open a terminal in `sections/07-advanced-python/project` relative to the development root. Run `uv run --locked python tests/test_project.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in your implementation with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Inspect the stage order before consuming the stream.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_project.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Add a stage that filters by prefix.


### Prepared error handling

The starter supplies reject(). Call it on an invalid case to stop the operation with ValueError. You choose the conditions and where to check them. The runner catches the error. The reference spells out the same raise directly with a specific message. Leave exception handling and type annotations as supplied until Section 08.
