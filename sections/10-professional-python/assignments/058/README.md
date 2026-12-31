# Private signups

Given email strings and a logger, count addresses containing @. Warn once per missing @ with only the zero-based index in the message 'invalid row 1' for the second row. Never log an address.

### Example

For a@b followed by secret return 1 and warn only invalid row 1.

## Your work

Implement [solve](starter/task.py). The runner and fixture setup are supplied. Use logging and add any required imports. Choose the data structures and error paths. Sketch a second edge case before running [the checks](tests/test_058.py).

## Verification from the student repository root

Run `uv run --locked python sections/10-professional-python/assignments/058/tests/test_058.py`. Expect a placeholder failure first, then All checks passed. Stop before the return and compare the first failing input with your prediction. Avoid evaluating calls or consuming iterators in Watches.

## Optional hint

Separate the decision from the diagnostic.

## After attempting

Compare [solution](solution/task.py) and [reasoning](solution/README.md). From the same root run `uv run --locked pytest -q sections/10-professional-python/assignments/058/tests/test_058.py` for the independent reference.


[Back to lesson 058](../../guide-058.md)
