# 045 | Modern Python Type Annotations

## Section 08 · Where should a bad value stop?

```text
045 describe a value -> 046 describe a capability
047 check real data -> 048 handle a specific failure
049 pause at the decision -> 050 isolate and retest the cause
```

The project keeps good configurations and reports bad fields. First we'll find out how doubling three can produce thirty-three.

A visitor counter says three people came in this morning. We expect twice as many this afternoon. The screen says thirty-three. Nobody typed that number. Where could the second three have come from?

## The same multiplication receives two different objects

```text
raw = "3" (annotated Any)
  +--> twice(raw)       value = "3"    str
  +--> twice(int(raw))  value = 3      int
```

The function sees whatever reaches the end of each arrow. Only one arrow goes through a conversion. If we put a type hint on the receiving end, does that add a conversion to the other path?

### Check the prediction

```text
"3" * 2 -> "33" -> display -> 33
 3  * 2 ->  6   -> display -> 6
display(None) -> missing    display(0) -> 0
```

Any allows this deliberately unsafe call past the checker. The annotation describes the intended contract. The two stops in twice show what arrived.

**Try it independently.** How do you distinguish a free rate from a missing code?

## Try the [prepared program](045-type-annotations.py)

After lesson 044, use the current development tree. All commands here start at the student repository root in PowerShell or a POSIX shell. Run `uv sync --locked` once.

Does writing Count make Python convert the argument before multiplication?

```
uv run --locked python sections/08-typing-errors-debugging/045-type-annotations.py
```

```text
33
6
missing 0
```



## Investigate

sections/08-typing-errors-debugging/045-type-annotations.py, line 7 in twice, at `return value * 2`. Inspect `value`. Expect '3' → 3. Follow the two stops in twice. At the first one, the value still has quotes around it. Multiplying text repeats it. At the next stop we have a number because the caller used int. The multiplication is identical. Changing the input changed the operation. Now compare the last two labels. Zero is a measurement. Missing means we couldn't measure anything. If we had checked whether the count was truthy, we'd have lost that distinction.

Inspect existing values. Calling a method in a watch may repeat a write or consume an iterator.

## Beyond the example

Essential · Keep zero distinct from absent data. For several counts, list[int] describes the elements. A dictionary such as dict[str, int] adds the key type. Neither declaration inspects incoming records. A type alias documents intent without creating a separate runtime class.

Change the thought experiment to the text 03. Predict the characters produced by repetition and then the numeric result after conversion.

### Further reading

Never describes a path that cannot return normally, such as a helper that always raises. None is a real value a caller can receive. A variable annotation alone need not create a value. For a collection of optional readings compare list[int | None] with list[int] | None.



## Independent practice

Design the lookup for a price list. A free ticket is a real offer. How will the caller tell it apart from a ticket we don't sell?

Read the [requirements](assignments/045/README.md), edit the [starter](assignments/045/starter/task.py) and inspect the [checks](assignments/045/tests/test_045.py). Run `uv run --locked python sections/08-typing-errors-debugging/assignments/045/tests/test_045.py`. Expect a failing check before your work and All checks passed afterwards. Then compare the [reference](assignments/045/solution/task.py) and [explanation](assignments/045/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
