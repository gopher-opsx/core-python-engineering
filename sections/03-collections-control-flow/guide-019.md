# Comprehensions and Collection Processing

## Same filter, different collections

```text
readings                2     5     5     9
value >= 5              no   yes   yes   yes
```

Both reports accept the same three readings. One asks for every qualifying reading after conversion. The other asks which levels occurred at least once. Do we need to preserve the second five in both?

### Check the prediction

```text
list:  value * 10            50    50    90
       eligible = [50, 50, 90]
set:   value                  5     5     9
       sorted(levels) = [5, 9]
```

These are separate passes. The list scales each accepted reading. The set retains unique original values before sorting.

**Try it independently.** Should two qualifying sales of the same item produce two entries?

## Essential

Read a comprehension by finding the source, the filter and then the output expression. List results retain iteration order and duplicates. Set results retain distinct values.

Run [the short example](focus/readings.py) from the repository root with `uv run --locked python sections/03-collections-control-flow/focus/readings.py`. Predict the result first. In VS Code break at `print("Eligible:", eligible)` and inspect `eligible` before stepping. If the value surprises you, trace its inputs back one statement.

## Optional deeper study

A dictionary comprehension needs a key and a value. When keys repeat the later value wins. A generator expression delays work until iteration and is consumed as you read it.

Try this in a personal copy: Change the cutoff to exclude every value. Compare the list and set results. Try a generator twice.

[Full original demonstration](019-comprehensions.py) · [Independent task](assignments/019/README.md) · [Python 3.14 reference](https://docs.python.org/3.14/tutorial/datastructures.html)

## Practice route

From the student root run `uv run --locked python sections/03-collections-control-flow/focus/readings.py`. Read the [brief](assignments/019/README.md), edit the [starter](assignments/019/starter/task.py) and run `uv run --locked python sections/03-collections-control-flow/assignments/019/tests/test_019.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/019/solution/task.py) and [walkthrough](assignments/019/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
