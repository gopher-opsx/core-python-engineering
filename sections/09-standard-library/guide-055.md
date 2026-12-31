# 055 | Database Programming with SQLite

Two people want adjacent seats. We start booking seat two, then discover that seat one already belongs to somebody else. Did we accidentally leave half a booking behind?

## A failed pair cannot undo an earlier booking

```text
time        statement              pending seats   committed
block 1     insert 1                    1              -
            exit normally            commit            1
block 2     insert 2                    2              1
            insert 1 again          duplicate          1
```

Seat two has been inserted, but the pair hasn't been confirmed. Seat one belongs to an earlier booking. If we cancel the work in progress, how far back should the cancellation reach?

### Check the prediction

```text
IntegrityError crosses block 2 -> rollback seat 2
handler SELECT -> remaining = [(1,)]
outer closing  -> connection closed
```

The columns separate uncommitted changes from committed changes within this in-memory database. The query runs after rollback and before the connection closes.

**Try it independently.** What should a guest list contain after the last insert in a batch fails?

## Try the [prepared program](055-sqlite-database.py)

After lesson 054, use the current development tree. All commands here start at the student repository root in PowerShell or a POSIX shell. Run `uv sync --locked` once.

What will the query find after the second insert fails?

```
uv run --locked python sections/09-standard-library/055-sqlite-database.py
```

```text
[(1,)]
```



## Investigate

sections/09-standard-library/055-sqlite-database.py, line 13 in <module>, at `print(remaining)`. Inspect `remaining`. Expect [(1,)]. There's one row, and it's seat one. Seat two was inserted in the failed transaction. The error crossed the transaction boundary before we caught it. That let the connection roll back the pair. The earlier reservation survived because it had already committed.

Inspect existing values. Calling a method in a watch may repeat a write or consume an iterator.

## Beyond the example

Essential · A transaction groups changes. closing manages lifetime. For persistence use a dedicated file path and reopen it to verify what survived. Bind values separately from SQL syntax. A one-element tuple needs a trailing comma. A query without ORDER BY offers no presentation order guarantee.

Draw a boundary around each commit. Which seat would survive if all three inserts shared one transaction?

### Further reading

This example uses the interpreter's default SQLite transaction behavior. An in-memory connection loses its database when closed. The capstone repeats the operation on a file and verifies it from another connection.



## Independent practice

Handle a batch of guest names. One has an apostrophe and another already appears on the list. Decide what the caller should see after a failed batch.

Read the [requirements](assignments/055/README.md), edit the [starter](assignments/055/starter/task.py) and inspect the [checks](assignments/055/tests/test_055.py). Run `uv run --locked python sections/09-standard-library/assignments/055/tests/test_055.py`. Expect a failing check before your work and All checks passed afterwards. Then compare the [reference](assignments/055/solution/task.py) and [explanation](assignments/055/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
