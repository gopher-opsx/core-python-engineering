# Reconcile reports

The union includes keys present on just one side. With integer values, None can safely represent absence. Defaulting a miss to zero would lose the difference between no entry and a recorded zero. Sorting keeps the result stable.

For tea 0 on one side and no tea on the other, return a list containing tea. Compare [the implementation](task.py) with [the checks](../tests/test_059.py).
