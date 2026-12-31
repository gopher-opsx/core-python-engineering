# Track reward points

Separate earning rules from a customer's running balance.

## Before you start

Functions and small stateful objects. Open [the starter](starter/task.py). Use the prepared shell and imports. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Implement earn(cents) giving one point per complete 100 cents for each nonnegative purchase. Store points independently in Wallet. add uses earn. Return the final points for the list.

### Sample data and expected result

solve([199, 101, 50]) returns 2.

## Verify

Open a terminal in `sections/06-object-oriented-python/assignments/037` relative to the development root. Run `uv run --locked python tests/test_037.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in your implementation with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Check the balance after each purchase. Round per order.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_037.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Add a redemption method.
