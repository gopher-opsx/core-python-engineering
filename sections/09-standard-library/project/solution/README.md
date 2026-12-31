# Attendance review

## The sum comes before the cutoff

```text
visits table    A 2     B 1     A 3
                  \_____________/
GROUP BY room     A = 5     B = 1
HAVING SUM(count) >= 2     keep A
totals = {"A": 5} -> json.dumps -> '{"A": 5}'
```

With a threshold of five the same room qualifies. Filtering each visit at five would have removed both contributors.

In [solve](task.py), conversion happens before insertion. A malformed count never reaches SQLite and a negative count cannot cancel a real visit. The parameter belongs to the grouped sum. Testing individual rows against five would discard both two and three even though they qualify together. The transaction finishes before the read and closing releases the connection. Compare the [edge cases](../tests/test_project.py).
