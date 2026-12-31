# 035 | Composition and Abstract Interfaces

## A desk delegates a calculation

```text
policy -----+
            +--> one Half instance implementing Rule.apply
desk.rule --+
```

The desk receives a rule when we build it. There's no second copy of the rule inside the desk. If we follow the price of ninety, which object decides what fraction to charge?

### Check the prediction

```text
desk.quote(90) -> self.rule.apply(90) -> 90 // 2 -> 45
```

The field belongs to the desk instance. The identity check confirms delegation to the same policy object.

**Try it independently.** Which object should know how to deliver a notice?

## Essential skill

Composition stores a reference to a collaborator. An abstract base class specifies operations concrete subclasses must implement before they can be instantiated.

[Open the example](035-composition-interfaces.py). Use the current development root and run `uv run --locked python sections/06-object-oriented-python/035-composition-interfaces.py`. Predict what changes before you press Enter.

### Investigation

Does the desk become a kind of discount rule?

In VS Code stop at `print("Quote:", desk.quote(90))` in module. Watch `desk.rule is policy`. Compare the first hit with `True`. No. The desk has a rule and delegates one calculation to that object.

## Optional depth

An abstract method can have a body. Satisfying an abstract name does not prove behavioral correctness. A simple function argument often works well for a single calculation.

Experiment in a personal copy: Create another rule that subtracts five and pass it to a second desk. Keep the first desk unchanged.

[Independent assignment](assignments/035/README.md) | [Primary reference](https://docs.python.org/3.14/library/abc.html)

## Practice route

From the student root run `uv run --locked python sections/06-object-oriented-python/035-composition-interfaces.py`. Read the [brief](assignments/035/README.md), edit the [starter](assignments/035/starter/task.py) and run `uv run --locked python sections/06-object-oriented-python/assignments/035/tests/test_035.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/035/solution/task.py) and [walkthrough](assignments/035/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
