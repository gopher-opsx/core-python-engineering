# Reconcile reports

Compare two item-to-count dictionaries. Return sorted names whose totals differ or whose keys are missing on either side. Empty and {'tea':0} differ.

### Example

For tea 0 on one side and no tea on the other, return a list containing tea.

## Your work

Implement [solve](starter/task.py). The runner and fixture setup are supplied. Use built-ins only and add any required imports. Choose the data structures and error paths. Sketch a second edge case before running [the checks](tests/test_059.py).

## Verification from the student repository root

Run `uv run --locked python sections/10-professional-python/assignments/059/tests/test_059.py`. Expect a placeholder failure first, then All checks passed. Stop before the return and compare the first failing input with your prediction. Avoid evaluating calls or consuming iterators in Watches.

## Optional hint

Build the union before comparing optional totals.

## After attempting

Compare [solution](solution/task.py) and [reasoning](solution/README.md). From the same root run `uv run --locked pytest -q sections/10-professional-python/assignments/059/tests/test_059.py` for the independent reference.


[Back to lesson 059](../../guide-059.md)
