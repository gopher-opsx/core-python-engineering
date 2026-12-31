# 046 | Advanced Typing and Protocols

We print a label for a parcel. Tomorrow a colleague wants to print one for a folder. Do we have to make a folder a kind of parcel just to reuse the printer?

## Picking a value and using its behavior

```text
job["mode"] = "print"
[Parcel()] -> first(items) -> Parcel instance
[42]       -> first(items) -> integer
```

Picking the first item doesn't require a printer. Printing a parcel label does require a method. If we separate those jobs, which function can we still use for the list of numbers?

### Check the prediction

```text
Parcel instance -> render(item) -> item.label() -> "fragile"
integer         -> print                         -> 42
Labelled requires label() returning str
```

These are two example paths. The program completes the parcel call first. The protocol does not wrap the parcel or add a method to it.

**Try it independently.** What would be lost if the supplier selection returned only a cost?

## Try the [prepared program](046-advanced-typing.py)

After lesson 045, use the current development tree. All commands here start at the student repository root in PowerShell or a POSIX shell. Run `uv sync --locked` once.

When render starts, has anything wrapped the parcel?

```
uv run --locked python sections/08-typing-errors-debugging/046-advanced-typing.py
```

```text
fragile
42
```



## Investigate

sections/08-typing-errors-debugging/046-advanced-typing.py, line 22 in render, at `return item.label()`. Inspect `type(item).__name__`. Expect 'Parcel'. The object is still a Parcel. We can follow the call directly into its label method and see where fragile comes from. Now look back at first. We use that helper again at the bottom and this time we get a number. The T connects the element type of a particular list to the result of that call. We didn't have to give up the information that the result is an integer.

Inspect existing values. Calling a method in a watch may repeat a write or consume an iterator.

## Beyond the example

Professional technique · Use a protocol when unrelated implementations share a small behavior. A single concrete class is simpler for one stable implementation. A type parameter bounded by a protocol can preserve a specific implementation type across a selection. Literal and TypedDict do no runtime screening.

Sketch a folder whose label takes a required argument. Explain why the existing zero-argument call would break.

### Further reading

Specialized reading. A generic class can keep a type across operations, for example a Box[T] holding a value of T. Older code may declare a TypeVar separately. Self tracks the receiving class for fluent methods. overload describes several call signatures backed by one implementation. Prefer ordinary narrowing with isinstance first. A custom TypeGuard narrows on success. TypeIs requires a compatible type and can narrow both branches. An incorrect predicate can mislead a checker.



## Independent practice

Compare two supplier quotes. Keep the original winning object so we can still use its other details. What should happen when the prices match?

Read the [requirements](assignments/046/README.md), edit the [starter](assignments/046/starter/task.py) and inspect the [checks](assignments/046/tests/test_046.py). Run `uv run --locked python sections/08-typing-errors-debugging/assignments/046/tests/test_046.py`. Expect a failing check before your work and All checks passed afterwards. Then compare the [reference](assignments/046/solution/task.py) and [explanation](assignments/046/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
