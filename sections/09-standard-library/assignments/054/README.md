# Library lookup

Use the supplied HTTPX client to GET /books/{number} with a two second timeout. Return the JSON title, None on 404 and propagate other HTTP failures. Leave client ownership with the caller.

### Example

A GET for book 1 returns Sea. Book 2 returns no title on 404. A 500 response raises an HTTP status error.

## Your work

Implement [solve](starter/task.py). The runner and fixture setup are supplied. Use httpx and add any required imports. Choose the data structures and error paths. Sketch a second edge case before running [the checks](tests/test_054.py).

## Verification from the student repository root

Run `uv run --locked python sections/09-standard-library/assignments/054/tests/test_054.py`. Expect a placeholder failure first, then All checks passed. Stop before the return and compare the first failing input with your prediction. Avoid evaluating calls or consuming iterators in Watches.

## Optional hint

Handle the permitted missing result before checking status.

## After attempting

Compare [solution](solution/task.py) and [reasoning](solution/README.md). From the same root run `uv run --locked pytest -q sections/09-standard-library/assignments/054/tests/test_054.py` for the independent reference.


[Back to lesson 054](../../guide-054.md)
