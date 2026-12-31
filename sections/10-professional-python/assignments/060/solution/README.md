# Release preflight

Deduplicate required names before inspecting the nested tables. Splitting the target and checking both trimmed pieces catches missing or extra separators. A plausible string can still point to a missing callable. Installation is the separate proof.

For required names a, b, b and only a mapped to shop:main, return a list containing b. Compare [the implementation](task.py) with [the checks](../tests/test_060.py).
