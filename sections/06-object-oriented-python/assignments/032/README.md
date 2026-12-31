# Catalog labels

Turn raw stock text into consistently labeled catalog entries.

## Before you start

Class defaults, class methods and static methods. Open [the starter](starter/task.py). Use the prepared shell and imports. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Give Stock a unit of pcs, a static clean that strips whitespace and a class method parse returning an instance built from cleaned text. label must include the current unit.

### Sample data and expected result

solve(" 7 ") returns "7 pcs".

## Verify

Open a terminal in `sections/06-object-oriented-python/assignments/032` relative to the development root. Run `uv run --locked python tests/test_032.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in your implementation with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Inspect the object returned by parse and its class.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_032.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Override unit on a subclass.
