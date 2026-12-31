# 038 | Iterables, Iterators and the Iterator Protocol

## Section 07 · When does work happen?

```text
038 cursor -> 039 pause at yield -> consume on demand
040 wrap a call      041 guarantee cleanup on exit
042 value behavior   043 field access   044 class creation
```

The project needs a registry and lazy stages. You won't need every advanced hook to build it. Let's follow one countdown cursor.

## The cursor moves even when the variable stays

```text
cursor = Countdown(3)
operation         returned values       remaining
next(cursor)             3                 2
```

We're looking at one cursor on three lines. The first request already used a value. If we now ask for everything left, where will that second request start?

### Check the prediction

```text
list(cursor)           [2, 1]              0
list(cursor)           []                  0
```

__iter__ returns the same object. Exhaustion raises StopIteration to the consumer. Watching remaining avoids consuming another value.

**Try it independently.** What should repeated requests do once the last ticket has been issued?

## Essential skill

An iterable supplies an iterator. An iterator returns itself from iter and supplies values through next until StopIteration.

[Open the example](038-iterators.py). Use the current development root and run `uv run --locked python sections/07-advanced-python/038-iterators.py`. Predict what changes before you press Enter.

### Investigation

Can I preview the first item for free?

In VS Code stop at `print(list(cursor))` in module. Watch `cursor.remaining`. Compare the first hit with `2`. Only if your design supports a separate pass or explicitly buffers that item. Ordinary next consumes it.

## Optional depth

A for loop requests an iterator once. An exhausted iterator must stay exhausted. A reusable collection typically creates a fresh cursor for each pass. Legacy integer indexing can also support iteration.

Experiment in a personal copy: Use two names for one countdown. Predict which value the second name sees after advancing the first.

[Independent assignment](assignments/038/README.md) | [Primary reference](https://docs.python.org/3.14/library/stdtypes.html#iterator-types)

## Practice route

From the student root run `uv run --locked python sections/07-advanced-python/038-iterators.py`. Read the [brief](assignments/038/README.md), edit the [starter](assignments/038/starter/task.py) and run `uv run --locked python sections/07-advanced-python/assignments/038/tests/test_038.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/038/solution/task.py) and [walkthrough](assignments/038/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
