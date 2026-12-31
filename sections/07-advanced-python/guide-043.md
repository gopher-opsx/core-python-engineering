# 043 | Descriptors and Attribute Management

## Which entry supplies box.units?

```text
Box.units -> Positive descriptor    key = "_units"
box.units = 3 -> __set__ -> vars(box)["_units"] = 3
direct dictionary write -> vars(box)["units"] = 99
```

There's a value under the exact spelling units. There's also a rule on the class that handles reading and writing that name. Which one gets the first chance to answer?

### Check the prediction

```text
box.units -> Positive.__get__ -> vars(box)["_units"] -> 3
vars(box) contains BOTH {"_units": 3, "units": 99}
```

This data descriptor takes precedence over the same-named instance entry. Direct dictionary mutation is a deliberate diagnostic example.

**Try it independently.** How can two fields on the same contact keep their stored values separate?

## Essential skill

A descriptor is an object on a class that participates in attribute access. A data descriptor with a getter takes priority over an instance dictionary entry of the same name.

[Open the example](043-descriptors.py). Use the current development root and run `uv run --locked python sections/07-advanced-python/043-descriptors.py`. Predict what changes before you press Enter.

### Investigation

Why return self for access through the class?

In VS Code stop at `print(box.units)` in module. Watch `vars(box).copy()`. Compare the first hit with `{'_units': 3, 'units': 99}`. When the instance is None there is no individual box to read. Exposing the descriptor makes inspection convenient.

## Optional depth

For ordinary object lookup find the first class candidate in the MRO. A data descriptor getter wins, then instance storage, then a non-data descriptor or class value. __getattr__ can handle a missing attribute. Specializing __getattribute__ can change this behavior.

Experiment in a personal copy: Create another Box, set its units to 8 and compare both dictionaries. Keep the descriptor on the class.

[Independent assignment](assignments/043/README.md) | [Primary reference](https://docs.python.org/3.14/howto/descriptor.html)

## Practice route

From the student root run `uv run --locked python sections/07-advanced-python/043-descriptors.py`. Read the [brief](assignments/043/README.md), edit the [starter](assignments/043/starter/task.py) and run `uv run --locked python sections/07-advanced-python/assignments/043/tests/test_043.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/043/solution/task.py) and [walkthrough](assignments/043/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
