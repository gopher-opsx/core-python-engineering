# 039 | Generators and Lazy Evaluation

## When a generator actually reads a row

```text
stream = positives([-2, 4, 7])   created, no row read
print("ready")                   ready
next(stream) -> read -2 -> skip -> read 4 -> yield 4
```

The caller asks for one answer. The generator has to look at two inputs to produce it. When the four crosses back, where should we leave our place in the loop?

### Check the prediction

```text
caller prints first 4      frame suspended at yield
list(stream) -> resume -> read 7 -> yield 7 -> finish
caller prints rest [7]     stream exhausted
```

At each yield stop the value is about to be delivered. Resume through the caller to see suspension. The next request continues from the saved frame.

**Try it independently.** How many stock records must be examined before the first matching alert?

## Essential skill

Calling a generator function returns a generator. Execution starts on demand and yield suspends the frame until another request.

[Open the example](039-generators.py). Use the current development root and run `uv run --locked python sections/07-advanced-python/039-generators.py`. Predict what changes before you press Enter.

### Investigation

Does lazy processing guarantee bounded memory?

In VS Code stop at `yield value` in positives. Watch `value`. Compare the first hit with `4`. Only when upstream and downstream stages also avoid retaining unbounded data.

## Optional depth

A generator is a one-pass iterator. A return ends it. Use yield from to delegate iteration. A generator expression evaluates its outermost iterable expression immediately, so constructing a pipeline need not be free.

Experiment in a personal copy: Replace the input with all negatives and use next with a default. Compare reads to emitted values.

[Independent assignment](assignments/039/README.md) | [Primary reference](https://docs.python.org/3.14/reference/expressions.html#yield-expressions)

## Practice route

From the student root run `uv run --locked python sections/07-advanced-python/039-generators.py`. Read the [brief](assignments/039/README.md), edit the [starter](assignments/039/starter/task.py) and run `uv run --locked python sections/07-advanced-python/assignments/039/tests/test_039.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/039/solution/task.py) and [walkthrough](assignments/039/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
