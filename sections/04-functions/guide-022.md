# Scope, Namespaces and Closures

## Two alarms remember different limits

```text
make_alarm(60) returns indoor  --> alarm + captured limit 60
make_alarm(80) returns outdoor --> alarm + captured limit 80
```

Both calls finish before we send a reading. Each leaves behind a function that can still reach its own limit. So when we supply seventy twice, what else do we need to know to predict the answer?

### Check the prediction

```text
later calls           reading     limit     reading >= limit
indoor(70)               70         60           True
outdoor(70)              70         80           False
```

The arrows connect returned functions to captured bindings. A closure retains access to a binding, not a frozen copy of every local variable.

**Try it independently.** If two savings rules see the same balance, why might only one succeed?

## Essential

A nested function can use a name bound by an enclosing function even after that outer call returns. Each factory call provides a separate binding for limit.

Run [the short example](focus/threshold.py) from the repository root with `uv run --locked python sections/04-functions/focus/threshold.py`. Predict the result first. In VS Code break at `return reading >= limit` and inspect `reading, limit` before stepping. If the value surprises you, trace its inputs back one statement.

## Optional deeper study

A closure uses a binding, not an automatic snapshot of a loop variable. To update a captured name through assignment use nonlocal when appropriate. Reading alone does not need it.

Try this in a personal copy: Create a third rule for 70 and apply all three to a reading of 70.

[Full original demonstration](022-scope-and-closures.py) · [Independent task](assignments/022/README.md) · [Python 3.14 reference](https://docs.python.org/3.14/reference/executionmodel.html)

## Practice route

From the student root run `uv run --locked python sections/04-functions/focus/threshold.py`. Read the [brief](assignments/022/README.md), edit the [starter](assignments/022/starter/task.py) and run `uv run --locked python sections/04-functions/assignments/022/tests/test_022.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/022/solution/task.py) and [walkthrough](assignments/022/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
