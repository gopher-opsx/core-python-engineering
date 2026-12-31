# Test a delivery rule

An implementation that charges through 20 passes ordinary small and large orders. Testing exactly 20 catches it. A function that ignores invalid quantities still needs a separate exception check. The runner passes functions into your test, so call the supplied fee each time.

At 19 expect 4. At 20 and 21 expect 0. At minus one expect ValueError. Compare [the implementation](task.py) with [the checks](../tests/test_056.py).
