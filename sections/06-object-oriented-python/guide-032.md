# 032 | Class Attributes and Method Types

## What a saved method remembers

```text
Parcel.parse("8") -> cls(int("8")) -> parcel
Parcel.unit = "kg"                   parcel.weight = 8
action = parcel.label   (no call yet)
```

We've kept a way to print a label later. When we finally call action, we don't pass a parcel. Where could it find the weight it needs?

### Check the prediction

```text
action.__self__ -> parcel
action() -> "8 kg"     Parcel.valid(8) -> True
```

The bound method retains its receiver. parse receives the class, label receives the instance and valid uses only its supplied number.

**Try it independently.** Which catalog operation needs the class and which needs the saved count?

## Essential skill

A bound method carries its receiver. A class method receives the class. A static method gets only the arguments supplied by the caller.

[Open the example](032-attributes-and-methods.py). Use the current development root and run `uv run --locked python sections/06-object-oriented-python/032-attributes-and-methods.py`. Predict what changes before you press Enter.

### Investigation

Why use cls when a factory could call Parcel directly?

In VS Code stop at `print("Bound:", action.__self__ is parcel)` in module. Watch `action.__self__ is parcel`. Compare the first hit with `True`. The bound class can be a subclass. Calling cls lets that subclass participate in construction.

## Optional depth

Instance lookup can shadow an ordinary class attribute. Mutating a shared class list affects every instance that uses it. Rebinding one instance attribute has a different effect.

Experiment in a personal copy: Change the class unit and inspect an instance with its own unit override.

[Independent assignment](assignments/032/README.md) | [Primary reference](https://docs.python.org/3.14/library/functions.html#classmethod)

## Practice route

From the student root run `uv run --locked python sections/06-object-oriented-python/032-attributes-and-methods.py`. Read the [brief](assignments/032/README.md), edit the [starter](assignments/032/starter/task.py) and run `uv run --locked python sections/06-object-oriented-python/assignments/032/tests/test_032.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/032/solution/task.py) and [walkthrough](assignments/032/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
