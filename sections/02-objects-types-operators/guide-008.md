# Strings and Modern String Formatting

## Which characters survive a slice?

```text
index       0 1 2 3 4 5 6 7 8 9 10 11 12
hostname    a p p - s e r v e r  -  0  1
[4:10]              s e r v e r
[::2]       a   p   s   r   e    -     1
```

Think of the stop position as a fence. We take the letters up to the fence. On the next row we start at the beginning again and visit every other position.

### Check the prediction

```text
service = "server"   sample = "apsre-1"
f"{service.upper()}-{hostname[-2:]}" -> SERVER-01
```

The final line shows the pieces assembled by the formatted string. The ticket uses service and the suffix, not the alternating sample.

**Try it independently.** Mark the index boundaries for a different library code.

## Essential

For text[start:stop:step], the stop is excluded. Start defaults to the beginning for a positive step. The sample app-server-01 at indices 0, 2, 4, 6, 8, 10 gives apsre-1.

Run [the short example](focus/labels.py) from the repository root with `uv run --locked python sections/02-objects-types-operators/focus/labels.py`. Predict the result first. In VS Code break at `print("Sample:", sample)` and inspect `sample` before stepping. If the value surprises you, trace its inputs back one statement.

## Optional deeper study

Slices make new strings. A negative step visits positions backwards. A step of zero raises ValueError. Code points and user-perceived characters need not coincide.

Try this in a personal copy: Compare the last two characters with the last two in reverse. Try an identifier with an extra hyphen.

[Full original demonstration](008-strings-and-formatting.py) · [Independent task](assignments/008/README.md) · [Python 3.14 reference](https://docs.python.org/3.14/library/stdtypes.html)

## Practice route

From the student root run `uv run --locked python sections/02-objects-types-operators/focus/labels.py`. Read the [brief](assignments/008/README.md), edit the [starter](assignments/008/starter/task.py) and run `uv run --locked python sections/02-objects-types-operators/assignments/008/tests/test_008.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/008/solution/task.py) and [walkthrough](assignments/008/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
