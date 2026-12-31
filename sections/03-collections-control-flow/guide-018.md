# Loops and Iteration Techniques

## Skip one day or end the batch

```text
day          1       2       3      4       5
amount      12       0       8     -1      90
operation   add    skip     add    stop     -
```

Some days produce no line of output. One reason is that there's nothing to add today. Another is that we've reached the end of the batch. Which one still lets us see tomorrow?

### Check the prediction

```text
total       12      12      20      20    unseen
printed    1 12      -     3 20      -      -
final      Batch: 20
```

At the two additions, total is still 0 and then 12 before the line runs. The skipped day keeps its position. The loop never visits 90.

**Try it independently.** Where should the rehearsal count advance relative to a skipped entry?

## Essential

A for loop asks an iterable for successive items. enumerate supplies a counter alongside the value. continue skips the remainder of this turn. break stops the loop entirely.

Run [the short example](focus/tally.py) from the repository root with `uv run --locked python sections/03-collections-control-flow/focus/tally.py`. Predict the result first. In VS Code break at `total += amount` and inspect `day, amount, total` before stepping. If the value surprises you, trace its inputs back one statement.

## Optional deeper study

An accumulator must start outside the loop. Check what happens when nothing qualifies. When pairing equal-length streams, zip with strict=True can expose missing values instead of silently truncating.

Try this in a personal copy: Move the closing marker to the beginning and predict the total. Then remove the marker entirely.

[Full original demonstration](018-loops-and-iteration.py) · [Independent task](assignments/018/README.md) · [Python 3.14 reference](https://docs.python.org/3.14/tutorial/controlflow.html)

## Practice route

From the student root run `uv run --locked python sections/03-collections-control-flow/focus/tally.py`. Read the [brief](assignments/018/README.md), edit the [starter](assignments/018/starter/task.py) and run `uv run --locked python sections/03-collections-control-flow/assignments/018/tests/test_018.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/018/solution/task.py) and [walkthrough](assignments/018/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
