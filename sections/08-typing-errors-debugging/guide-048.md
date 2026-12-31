# 048 | Professional Exception Handling

Three counts come in together. One is readable and two are damaged. If we stop at the first bad entry, someone has to fix that entry and run the batch again just to find the next one.

## How a conversion error reaches the batch

```text
caller invokes parse(raw)
  "3" -> int succeeds -> else returns 3 -> print
  "x" -> ValueError -> raise Invalid from cause
                         |
                         v
                  caller catches Invalid
```

The conversion knows why it failed. The loop knows whether it can keep going. How do we let the loop make that choice without losing the reason the conversion failed?

### Check the prediction

```text
errors.append(error)  first "x", then "?"
errors -> ExceptionGroup("batch", errors)
       -> except* Invalid -> 2 ValueError
       -> finally         -> batch closed
```

Two is the number of matching exceptions. ValueError is the first member's cause. The catch is inside the loop, so the next input still gets a turn.

**Try it independently.** When should a port error carry a conversion cause?

## Try the [prepared program](048-exception-handling.py)

After lesson 047, use the current development tree. All commands here start at the student repository root in PowerShell or a POSIX shell. Run `uv sync --locked` once.

When we reach the second bad value, what information from the first one is still available?

```
uv run --locked python sections/08-typing-errors-debugging/048-exception-handling.py
```

```text
3
2 ValueError
batch closed
```



## Investigate

sections/08-typing-errors-debugging/048-exception-handling.py, line 19 in <module>, at `errors.append(error)`. Inspect `text`. Expect 'x' → '?'. Watch text on successive visits. The loop is still making progress. Before the second append there's already one failure in errors. Now move to the summary. We have two exceptions, and we can follow the first one's cause back to ValueError. A broad catch around the whole loop would make it much harder to tell whether conversion failed or our own code broke.

Inspect existing values. Calling a method in a watch may repeat a write or consume an iterator.

## Beyond the example

Essential · Catch the narrowest recoverable error near the operation. A bare raise inside a handler propagates the current failure. Explicit chaining translates it while keeping the cause. Use an exception group only when callers benefit from handling several failures together.

Trace 3, x and ? separately. Identify the branch that would change if you moved the try outside the loop.

### Further reading

Group handling belongs to independent failures. In ordinary sequential code prefer one narrow handler. Finally also runs when a return unwinds a block. A return inside finally can obscure the original result or exception.



## Independent practice

Give the port parser a stable error for bad text. Pass an unexpected object too. Should a programming mistake be reported as a typing mistake by the user?

Read the [requirements](assignments/048/README.md), edit the [starter](assignments/048/starter/task.py) and inspect the [checks](assignments/048/tests/test_048.py). Run `uv run --locked python sections/08-typing-errors-debugging/assignments/048/tests/test_048.py`. Expect a failing check before your work and All checks passed afterwards. Then compare the [reference](assignments/048/solution/task.py) and [explanation](assignments/048/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
