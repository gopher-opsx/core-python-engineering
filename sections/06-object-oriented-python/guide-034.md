# 034 | Inheritance, Polymorphism and MRO

## Search direction and return direction

```text
Final.__mro__   Final -> Signed -> Dated -> Base -> object
render calls             Signed -> Dated -> Base
```

We enter Signed before Dated. Each waits for the next method to finish before adding its own word. Which method gets to add a word first on the way back?

### Check the prediction

```text
return from Base     "report"
       from Dated    "report dated"
       from Signed   "report dated signed"
```

super continues along the receiver's method resolution order. Base ends this call chain. The order of suffixes follows returns, not entry.

**Try it independently.** In which order must your label modifiers return their text?

## Essential skill

A method call starts with the actual object's class. super continues after the current class in that object's method resolution order.

[Open the example](034-inheritance-polymorphism.py). Use the current development root and run `uv run --locked python sections/06-object-oriented-python/034-inheritance-polymorphism.py`. Predict what changes before you press Enter.

### Investigation

Why does dated appear before signed?

In VS Code stop at `print("Order:", order)` in module. Watch `order`. Compare the first hit with `['Final', 'Signed', 'Dated', 'Base', 'object']`. The first override waits for its delegated call to finish. Each suffix is appended while returning.

## Optional depth

Python uses a consistent linearization for multiple inheritance. Cooperative overrides need compatible signatures and a shared convention for ending the chain. An inconsistent base order can prevent class creation.

Experiment in a personal copy: Exchange the two bases of Final and predict both the lookup order and the final string.

[Independent assignment](assignments/034/README.md) | [Primary reference](https://docs.python.org/3.14/tutorial/classes.html#inheritance)

## Practice route

From the student root run `uv run --locked python sections/06-object-oriented-python/034-inheritance-polymorphism.py`. Read the [brief](assignments/034/README.md), edit the [starter](assignments/034/starter/task.py) and run `uv run --locked python sections/06-object-oriented-python/assignments/034/tests/test_034.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/034/solution/task.py) and [walkthrough](assignments/034/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
