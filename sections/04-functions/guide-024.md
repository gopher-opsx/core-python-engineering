# Recursion and Functional Utilities

## Waiting calls and remembered answers

```text
first descent, newest waiting call at bottom
ways(4) waits for ways(3), then ways(2)
  ways(3) waits for ways(2), then ways(1)
    ways(2) needs ways(1) + ways(0)
      base cases return 1 each
```

At the top, four is still waiting for an answer. At the bottom, the job is small enough to answer directly. As we work back up, which of the smaller questions have we already answered?

### Check the prediction

```text
return path     ways(2) = 2
                ways(3) = 2 + 1 = 3  [hit: ways(1)]
                ways(4) = 3 + 2 = 5  [hit: ways(2)]
repeat          ways(4) = 5          [hit: ways(4)]
```

The indented rows show logical calls, omitting the cache wrapper. A cache hit returns without entering the function body. There are three hits across both top-level requests.

**Try it independently.** Which smaller parcel number guarantees progress toward one digit?

## Essential

With steps of size one or two, each route starts with one of two moves. Reduce the remaining steps accordingly. Zero remaining means one completed route. Caching avoids solving the same smaller input again.

Run [the short example](focus/stairs.py) from the repository root with `uv run --locked python sections/04-functions/focus/stairs.py`. Predict the result first. In VS Code break at `return ways(steps - 1) + ways(steps - 2)` and inspect `steps` before stepping. If the value surprises you, trace its inputs back one statement.

## Optional deeper study

A cache retains arguments and results. Only cache a calculation when repeated inputs should give the same result. A loop avoids deep call stacks. Cache statistics depend on which calls have already run.

Try this in a personal copy: Start a fresh process and compare the hit count before and after a repeated request.

[Full original demonstration](024-recursion-and-functools.py) · [Independent task](assignments/024/README.md) · [Python 3.14 reference](https://docs.python.org/3.14/library/functools.html#functools.cache)

## Practice route

From the student root run `uv run --locked python sections/04-functions/focus/stairs.py`. Read the [brief](assignments/024/README.md), edit the [starter](assignments/024/starter/task.py) and run `uv run --locked python sections/04-functions/assignments/024/tests/test_024.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/024/solution/task.py) and [walkthrough](assignments/024/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
