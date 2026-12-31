# 040 | Decorators and Function Wrappers

## Two paths into the same formatter

```text
badge("  A  ") -> wrapper(text) -> strip -> fn("A")
badge.__wrapped__("  A  ") --------------> original function
```

Follow the spaces either side of the letter. The two calls reach the same formatting code. Only one route gives that code a chance to see the original spaces.

### Check the prediction

```text
badge.__name__        badge    (metadata preserved by wraps)
through wrapper       [A]
direct call           [  A  ]
```

The program prints the name first. This comparison groups the two call routes. The wrapper stop is reached only on the decorated route.

**Try it independently.** Where should a call counter change if the original function raises?

## Essential skill

A decorator receives a function and returns the object to bind to its name. A wrapper can adapt calls while functools.wraps preserves selected metadata.

[Open the example](040-decorators.py). Use the current development root and run `uv run --locked python sections/07-advanced-python/040-decorators.py`. Predict what changes before you press Enter.

### Investigation

Does wraps change what arguments the wrapper accepts?

In VS Code stop at `return fn(text)` in tidy.<locals>.wrapper. Watch `text`. Compare the first hit with `'A'`. No. Forward arguments explicitly and design a suitable signature.

## Optional depth

Decorator expressions are evaluated at definition time. Stacked decorators apply from the bottom up. The __wrapped__ link supports inspection and can bypass wrapper behavior, so wrapping alone is no security boundary.

Experiment in a personal copy: Compare badge with badge.__wrapped__ on whitespace alone. Inspect both names and their identity.

[Independent assignment](assignments/040/README.md) | [Primary reference](https://docs.python.org/3.14/library/functools.html#functools.wraps)

## Practice route

From the student root run `uv run --locked python sections/07-advanced-python/040-decorators.py`. Read the [brief](assignments/040/README.md), edit the [starter](assignments/040/starter/task.py) and run `uv run --locked python sections/07-advanced-python/assignments/040/tests/test_040.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/040/solution/task.py) and [walkthrough](assignments/040/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
