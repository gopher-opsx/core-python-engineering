# Travel preferences

Combine an agency's defaults with an individual traveler's choices without changing the originals.

## Before you start

Use dictionary merging and get. Open [the starter](starter/task.py). Keep the prepared function shell unless the task specifically asks you to change its signature. The checks supply sample calls. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

The word `return` sends an answer to the checker. Keep the indentation of the supplied lines. If the result needs two parts, use `return first, second` with your own values.

## Requirements and acceptance

Build a fresh flat dictionary with traveler values taking priority. Return the merged dictionary and its seat value, falling back to "any" only when missing. Preserve empty strings.

### Sample data and expected result

solve({"meal":"veg"}, {"meal":"none"}) returns ({"meal":"none"}, "any").

## Verify

Open a terminal in `sections/03-collections-control-flow/assignments/015` relative to the development root. Run `uv run --locked python tests/test_015.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in solve with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Inspect the keys after merging. Try an empty seat string as a deliberate value.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_015.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Compare a third set of overrides from a booking agent.
