# Lambda and Higher-Order Functions

## What the sorting key sees

```text
offers / rows    ("Bus",9)    ("Rail",5)    ("Bike",5)
key(row)              9             5             5
```

The key gives us a number for comparison. The result still needs the complete offer. Rail and Bike have the same price. Which one did we meet first?

### Check the prediction

```text
sorted result    ("Rail",5)   ("Bike",5)    ("Bus",9)
original offers   Bus          Rail          Bike
```

The key reads row[1]. Stable sorting preserves input order on a tie. The new list leaves offers unchanged.

**Try it independently.** For equal scores, which order should the task board preserve?

## Essential

A function can receive another function. Pass the callable itself to key. sorted asks for one comparison value per record and returns a new list.

Run [the short example](focus/ranking.py) from the repository root with `uv run --locked python sections/04-functions/focus/ranking.py`. Predict the result first. In VS Code break at `return sorted(rows, key=key)` and inspect `rows` before stepping. If the value surprises you, trace its inputs back one statement.

## Optional deeper study

Sorting is stable. Equal keys keep their original order. A tuple key gives secondary ordering when desired. A named function is convenient for stepping through more involved rules.

Try this in a personal copy: Add a second item with the same price. Predict which one appears first after sorting.

[Full original demonstration](023-higher-order-functions.py) · [Independent task](assignments/023/README.md) · [Python 3.14 reference](https://docs.python.org/3.14/library/functions.html#sorted)

## Practice route

From the student root run `uv run --locked python sections/04-functions/focus/ranking.py`. Read the [brief](assignments/023/README.md), edit the [starter](assignments/023/starter/task.py) and run `uv run --locked python sections/04-functions/assignments/023/tests/test_023.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/023/solution/task.py) and [walkthrough](assignments/023/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
