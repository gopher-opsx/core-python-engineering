# 044 | Advanced Class Features and Metaprogramming

## Registration happens before construction

```text
formats = {}
define Upper(Export, key="upper")
       -> Export.__init_subclass__  [cls: Upper, key: "upper"]
       -> formats["upper"] = Upper
```

What should the dictionary hold at this point? We want to choose a class by name today and create an object from it later. Those are two different steps.

### Check the prediction

```text
sorted(formats) -> ["upper"]
formats["upper"]() -> instance -> render("invoice") -> INVOICE
```

The hook receives the new class implicitly. The diagram names that binding explicitly. The first print proves registration preceded construction.

**Try it independently.** How would you distinguish an inherited label from one written by a new handler?

## Essential skill

A base class can use __init_subclass__ to inspect or register derived classes at definition time. The hook receives the new class.

[Open the example](044-metaprogramming.py). Use the current development root and run `uv run --locked python sections/07-advanced-python/044-metaprogramming.py`. Predict what changes before you press Enter.

### Investigation

Can this discover a class in a file Python never loads?

In VS Code stop at `print(sorted(formats))` in module. Watch `list(formats)`. Compare the first hit with `['upper']`. No. The class statement has to execute for this hook to run.

## Optional depth

Consume the keywords you own and delegate remaining keywords cooperatively. Registration depends on importing the defining module. Dynamic class creation with type and custom metaclasses offer broader control but introduce additional interactions with inheritance.

Experiment in a personal copy: In a separate copy declare a second exporter with the same key. Observe when the definition fails relative to the first print.

[Independent assignment](assignments/044/README.md) | [Primary reference](https://docs.python.org/3.14/reference/datamodel.html#customizing-class-creation)

## Practice route

From the student root run `uv run --locked python sections/07-advanced-python/044-metaprogramming.py`. Read the [brief](assignments/044/README.md), edit the [starter](assignments/044/starter/task.py) and run `uv run --locked python sections/07-advanced-python/assignments/044/tests/test_044.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/044/solution/task.py) and [walkthrough](assignments/044/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
