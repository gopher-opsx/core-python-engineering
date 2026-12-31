# Room attendance report

## The threshold applies to a room

```text
CSV rows in order     A,2    B,1    A,3
minimum = 2           compare each room's TOTAL
output format         JSON object
```

The driver uses two. Five is a comparison case. Parse and clean the rows, insert valid visits, use the prepared grouped query and serialize the result.

Given CSV text with room,count and an integer threshold, discard blank rooms and nonpositive or malformed integer counts. Trim names, combine repeat visits in SQLite with parameterized inserts, then return JSON mapping rooms meeting the inclusive total threshold to totals. Close the database. Sample A,2 then B,1 then A,3 at threshold 2 gives only A with 5. Break before the SELECT and predict which rows survived parsing.

## Your work

Implement [solve](starter/task.py). The runner is supplied. Import csv, json, sqlite3, closing from contextlib and StringIO from io as needed. Choose the data structures and error paths. Sketch a second edge case before running [the checks](tests/test_project.py).

## Verification from the student repository root

Run `uv run --locked python sections/09-standard-library/project/tests/test_project.py`. Expect a placeholder failure first, then All checks passed. Stop before the return and compare the first failing input with your prediction. Avoid evaluating calls or consuming iterators in Watches.

## Optional hint

Filter totals with HAVING SUM(count) >= ? after GROUP BY room. Use closing around the connection.

## After attempting

Compare [solution](solution/task.py) and [reasoning](solution/README.md). From the same root run `uv run --locked pytest -q sections/09-standard-library/project/tests/test_project.py` for the independent reference.


The starter supplies GROUP_TOTALS. Pass this statement to the connection with (minimum,) after inserting valid visits into visits(room TEXT, count INTEGER). GROUP BY combines the rows for each room and HAVING selects the combined totals. The database returns pairs you can turn into a dictionary. You own validation, inserts, transaction scope, cleanup and JSON output.
