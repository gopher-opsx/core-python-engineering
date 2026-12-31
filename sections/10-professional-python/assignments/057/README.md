# Printable roster

Annotate solve with list[str | None] input and list[str] return. Document it. Trim strings and omit blank or missing names, preserving order and duplicates. [None,' A '] gives ['A'].

### Example

An input of None, spaces, A and A keeps both copies of A.

## Your work

Implement [solve](starter/task.py). The runner and fixture setup are supplied. Use built-ins only and add any required imports. Choose the data structures and error paths. Sketch a second edge case before running [the checks](tests/test_057.py).

## Verification from the student repository root

Run `uv run --locked python sections/10-professional-python/assignments/057/tests/test_057.py`. Expect a placeholder failure first, then All checks passed. Stop before the return and compare the first failing input with your prediction. Avoid evaluating calls or consuming iterators in Watches.

## Optional hint

Narrow each element before calling a string method.

## After attempting

Compare [solution](solution/task.py) and [reasoning](solution/README.md). From the same root run `uv run --locked pytest -q sections/10-professional-python/assignments/057/tests/test_057.py` for the independent reference.


[Back to lesson 057](../../guide-057.md)
