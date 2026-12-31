# Release preflight

Given TOML text and required command names, return sorted unique required commands missing or lacking a module:function target with both parts nonblank and exactly one colon. Missing tables count as empty. Assume string values.

### Example

For required names a, b, b and only a mapped to shop:main, return a list containing b.

## Your work

Implement [solve](starter/task.py). The runner and fixture setup are supplied. Use tomllib and add any required imports. Choose the data structures and error paths. Sketch a second edge case before running [the checks](tests/test_060.py).

## Verification from the student repository root

Run `uv run --locked python sections/10-professional-python/assignments/060/tests/test_060.py`. Expect a placeholder failure first, then All checks passed. Stop before the return and compare the first failing input with your prediction. Avoid evaluating calls or consuming iterators in Watches.

## Optional hint

Parse the project and scripts tables independently.

## After attempting

Compare [solution](solution/task.py) and [reasoning](solution/README.md). From the same root run `uv run --locked pytest -q sections/10-professional-python/assignments/060/tests/test_060.py` for the independent reference.


[Back to lesson 060](../../guide-060.md)
