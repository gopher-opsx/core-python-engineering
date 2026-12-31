# 042 | Python Data Model and Special Methods

## Two instances can represent one station

```text
a -> Station A    code = "HQ"
b -> Station B    code = "HQ"
a is b -> False            a == b -> True
```

Imagine keeping a list of places to visit. We received two objects, but both describe the same station. Should a set of destinations count one stop or two?

### Check the prediction

```text
equal objects -> equal hashes here -> len({a, b}) = 1
str(a) -> "hq"          stored code remains "HQ"
```

The frozen data class supplies compatible equality and hashing. Matching hashes alone would not establish equality. Display formatting leaves the code unchanged.

**Try it independently.** Which fields should determine whether two route keys represent the same trip?

## Essential skill

Identity asks whether two references designate one object. Equality uses the type's comparison rules. Hashable equal values must have equal hashes.

[Open the example](042-python-data-model.py). Use the current development root and run `uv run --locked python sections/07-advanced-python/042-python-data-model.py`. Predict what changes before you press Enter.

### Investigation

If two keys have the same hash are they equal?

In VS Code stop at `print(len({a, b}), str(a))` in module. Watch `a==b,hash(a)==hash(b)`. Compare the first hit with `(True, True)`. They might collide. Equality still matters.

## Optional depth

A frozen dataclass with generated equality normally gets a generated hash. Every included field must itself be hashable. Freezing is shallow. Handwritten __eq__ should generally return NotImplemented for unsupported types so Python can consider the other operand.

Experiment in a personal copy: Compare Station("HQ") with Station("hq"). Compare their displayed strings separately.

[Independent assignment](assignments/042/README.md) | [Primary reference](https://docs.python.org/3.14/reference/datamodel.html)

## Practice route

From the student root run `uv run --locked python sections/07-advanced-python/042-python-data-model.py`. Read the [brief](assignments/042/README.md), edit the [starter](assignments/042/starter/task.py) and run `uv run --locked python sections/07-advanced-python/assignments/042/tests/test_042.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/042/solution/task.py) and [walkthrough](assignments/042/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
