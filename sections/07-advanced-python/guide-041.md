# 041 | Context Managers and Resource Management

## Cleanup runs before the outer handler

```text
lease enters       events.append("reserve")
yield "desk"  ---> with block appends place
                   raises ValueError("cancelled")
```

The block has the desk when the cancellation happens. The person handling the error is outside the block. Who gets control in between, while the desk still needs to be released?

### Check the prediction

```text
lease resumes      finally appends "release"
outer handler      appends "cancelled"
events = ["reserve", "desk", "release", "cancelled"]
```

The release breakpoint is before the append. The handler records the cancellation after cleanup. Inspect the list without appending anything.

**Try it independently.** What value must be saved before changing a temporary setting?

## Essential skill

A with statement arranges exit after successful entry, including when the body raises. A generator context manager yields once and can put cleanup in finally.

[Open the example](041-context-managers.py). Use the current development root and run `uv run --locked python sections/07-advanced-python/041-context-managers.py`. Predict what changes before you press Enter.

### Investigation

Does finally guarantee cleanup after a process is killed?

In VS Code stop at `events.append("release")` in lease. Watch `events.copy()`. Compare the first hit with `['reserve', 'desk']`. No. It handles ordinary Python control flow. External recovery may still be needed.

## Optional depth

A truthy __exit__ result suppresses a body exception. In a contextmanager generator that exception is thrown back at yield. Catching it and finishing normally can silently suppress it. Acquisition failures before entry need their own cleanup.

Experiment in a personal copy: Run a copy without the deliberate exception. Compare release events and which handler runs.

[Independent assignment](assignments/041/README.md) | [Primary reference](https://docs.python.org/3.14/library/contextlib.html)

## Practice route

From the student root run `uv run --locked python sections/07-advanced-python/041-context-managers.py`. Read the [brief](assignments/041/README.md), edit the [starter](assignments/041/starter/task.py) and run `uv run --locked python sections/07-advanced-python/assignments/041/tests/test_041.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/041/solution/task.py) and [walkthrough](assignments/041/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
