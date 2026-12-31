# Message delivery

Let the same notifier use different output channels.

## Before you start

Composition with a supplied abstract interface. Open [the starter](starter/task.py). Use the prepared shell and imports. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Store a Channel in Notice and pass the message to send once. Return the channel result. The supplied solve uses a Local channel. Never hardcode the prefix in Notice.

### Sample data and expected result

solve("ready") returns "local ready".

## Verify

Open a terminal in `sections/06-object-oriented-python/assignments/035` relative to the development root. Run `uv run --locked python tests/test_035.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in your implementation with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Inspect the identity of the channel inside Notice.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_035.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Implement another channel that stores a history.
