# Test a delivery rule

Implement solve as a reusable test accepting a fee function. Shipping costs 4 below 20, then zero. Negative orders raise ValueError. Catch incorrect boundary, price and missing rejection with AssertionError or pytest.raises. The runner supplies good and faulty implementations.

### Example

At 19 expect 4. At 20 and 21 expect 0. At minus one expect ValueError.

## Your work

Implement [solve](starter/task.py). The runner and fixture setup are supplied. Use pytest and add any required imports. Choose the data structures and error paths. Sketch a second edge case before running [the checks](tests/test_056.py).

## Verification from the student repository root

Run `uv run --locked python sections/10-professional-python/assignments/056/tests/test_056.py`. Expect a placeholder failure first, then All checks passed. Stop before the return and compare the first failing input with your prediction. Avoid evaluating calls or consuming iterators in Watches.

## Optional hint

Try both sides of the threshold and check the exception type.

## After attempting

Compare [solution](solution/task.py) and [reasoning](solution/README.md). From the same root run `uv run --locked pytest -q sections/10-professional-python/assignments/056/tests/test_056.py` for the independent reference.


[Back to lesson 056](../../guide-056.md)
