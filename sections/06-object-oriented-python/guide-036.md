# 036 | Dataclasses and Modern Data Models

## Equal tickets need independent tag lists

```text
one -> Ticket("Issue") -> tags A []
two -> Ticket("Issue") -> tags B []
          one == two -> True
```

Both tickets start with the same information. That makes them equal for now. Should adding a tag to one ticket also label the other?

### Check the prediction

```text
one.tags.append("urgent")
A ["urgent"]     B []       one.tags is two.tags -> False
                            one == two           -> False
```

default_factory calls list for each instance. Equality compares fields while identity checks whether the lists are shared.

**Try it independently.** What would prove two packing lists share no mutable storage?

## Essential skill

A dataclass derives common methods from annotated fields. field(default_factory=list) calls list separately for each omitted argument.

[Open the example](036-dataclasses.py). Use the current development root and run `uv run --locked python sections/06-object-oriented-python/036-dataclasses.py`. Predict what changes before you press Enter.

### Investigation

Does an annotation validate every value?

In VS Code stop at `print("Shared:", one.tags is two.tags)` in module. Watch `one.tags is two.tags`. Compare the first hit with `False`. Annotations identify fields and support tooling. Runtime validation needs an explicit check.

## Optional depth

Generated equality normally checks same concrete type and compared fields. Frozen records still can contain mutable objects. A factory does not clone a list explicitly supplied by the caller.

Experiment in a personal copy: Supply the same list explicitly to two tickets and compare that with omitting the argument.

[Independent assignment](assignments/036/README.md) | [Primary reference](https://docs.python.org/3.14/library/dataclasses.html)

## Practice route

From the student root run `uv run --locked python sections/06-object-oriented-python/036-dataclasses.py`. Read the [brief](assignments/036/README.md), edit the [starter](assignments/036/starter/task.py) and run `uv run --locked python sections/06-object-oriented-python/assignments/036/tests/test_036.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/036/solution/task.py) and [walkthrough](assignments/036/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
