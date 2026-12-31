# Guest list

Use an idle caller-owned SQLite connection with guests(name TEXT PRIMARY KEY). Add a batch atomically using parameters. Return all names in SQL order. On duplicates roll back the batch and propagate IntegrityError.

### Example

With Z already saved, a batch containing A then Z fails and leaves just Z. An empty batch lists existing names.

## Your work

Implement [solve](starter/task.py). The runner and fixture setup are supplied. Use sqlite3 and add any required imports. Choose the data structures and error paths. Sketch a second edge case before running [the checks](tests/test_055.py).

## Verification from the student repository root

Run `uv run --locked python sections/09-standard-library/assignments/055/tests/test_055.py`. Expect a placeholder failure first, then All checks passed. Stop before the return and compare the first failing input with your prediction. Avoid evaluating calls or consuming iterators in Watches.

## Optional hint

Select after the transaction. Leave connection cleanup to the caller.

## After attempting

Compare [solution](solution/task.py) and [reasoning](solution/README.md). From the same root run `uv run --locked pytest -q sections/09-standard-library/assignments/055/tests/test_055.py` for the independent reference.


[Back to lesson 055](../../guide-055.md)
