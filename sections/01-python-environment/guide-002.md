# How Python Executes Code

## When a name gets a value

```text
saved file             running program
seats = 4         -->  seats  4
price = 12        -->  price 12
                       due    (no value yet)
```

The left side stays the same when we run the file. The right side grows as each instruction finishes. If we stopped just before the multiplication, which two numbers could we already inspect?

### Check the prediction

```text
due = seats * price -> due   48
print("Due:", due)  -> terminal  Due: 48
```

At the print line, due already holds 48. Printing displays the result of earlier work. The sketch omits compilation to focus on execution order.

**Try it independently.** Draw the subtraction for guest passes before calculating takings.

## Essential

A source file contains instructions. CPython parses the syntax and compiles a code object before running the module. Only execution binds the result to a name. The interpreter does this for you.

Run [the short example](focus/execution.py) from the repository root with `uv run --locked python sections/01-python-environment/focus/execution.py`. Predict the result first. In VS Code break at `print("Due:", due)` and inspect `due` before stepping. If the value surprises you, trace its inputs back one statement.

## Optional deeper study

The long example displays a syntax tree, code object and disassembly. Instruction names and offsets can change between Python builds. Inspect the final namespace instead of memorizing bytes. Never run unknown input through exec.

Try this in a personal copy: Change the seats to five and predict which line first needs the new value.

[Full original demonstration](002-python-execution-model.py) · [Independent task](assignments/002/README.md) · [Python 3.14 reference](https://docs.python.org/3.14/library/dis.html)

## Practice route

From the student root run `uv run --locked python sections/01-python-environment/focus/execution.py`. Read the [brief](assignments/002/README.md), edit the [starter](assignments/002/starter/task.py) and run `uv run --locked python sections/01-python-environment/assignments/002/tests/test_002.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/002/solution/task.py) and [walkthrough](assignments/002/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
