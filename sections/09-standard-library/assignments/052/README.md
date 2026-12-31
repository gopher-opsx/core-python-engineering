# Export options

Read a JSON object. An explicit FORMAT in env overrides its format, then default to csv. Return csv or json in lowercase after trimming. Raise ValueError for nonstrings or unknown selections, including blank overrides.

### Example

With JSON {"format":"json"} and FORMAT set to " CSV ", return csv. A blank override raises ValueError.

## Your work

Implement [solve](starter/task.py). The runner and fixture setup are supplied. Use json and add any required imports. Choose the data structures and error paths. Sketch a second edge case before running [the checks](tests/test_052.py).

## Verification from the student repository root

Run `uv run --locked python sections/09-standard-library/assignments/052/tests/test_052.py`. Expect a placeholder failure first, then All checks passed. Stop before the return and compare the first failing input with your prediction. Avoid evaluating calls or consuming iterators in Watches.

## Optional hint

Decide which value wins before normalizing.

## After attempting

Compare [solution](solution/task.py) and [reasoning](solution/README.md). From the same root run `uv run --locked pytest -q sections/09-standard-library/assignments/052/tests/test_052.py` for the independent reference.


[Back to lesson 052](../../guide-052.md)
