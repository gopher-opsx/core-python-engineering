# Select a supplier

Preserve a concrete supplier type while comparing prices.

## Before you start

Use a protocol with a cost method and a bounded type parameter. Open [the starter](starter/task.py). Use the prepared shell and imports. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Use the supplied Priced with cost returning int. Implement solve with a single type parameter bounded by Priced. Accept two values of that type and return the cheaper object, preferring the first on ties.

### Sample data and expected result

A costs 4 and B costs 3. Return B itself.

## Verify

Open a terminal in `sections/08-typing-errors-debugging/assignments/046` relative to the development root. Run `uv run --locked python tests/test_046.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in your implementation with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Type syntax

In a function header, [T: Priced] gives T a bound. Refer to T in parameter and return annotations when you want the selection to preserve the concrete type.

## Debugging hint

Compare costs without constructing a new supplier.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_046.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Support a list of quotes.


[Back to lesson 046](../../guide-046.md)
