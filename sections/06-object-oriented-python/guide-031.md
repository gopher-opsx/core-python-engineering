# 031 | Classes, Objects and Initialization

## Section 06 · Who owns the changing value?

```text
031 instances -> 032 methods -> 033 protect a write
034 variation by inheritance   035 delegate to a collaborator
036 records with fields  ----> 037 state and calculation
```

For the project a register will track which assets can be lent out. Begin with two travel passes that start with the same number of rides.

## Shared method, separate ride counts

```text
                 Pass.board
                    |
first  -> Pass A    |     second -> Pass B
          remaining 3               remaining 3
```

One method describes how to use a ride. We still need to know whose ride it is. The name before the dot chooses the pass that the method will work on.

### Check the prediction

```text
first.board() -> self is A
                 A.remaining: 3 -> 2
                 B.remaining: 3 unchanged
```

A and B label distinct instances. Only the selected instance supplies self during this call.

**Try it independently.** Can one reader advance a page without moving the other reader?

## Essential skill

Each call to Pass creates an instance. The initializer gives that instance a remaining count. The board method changes its receiver.

[Open the example](031-classes-and-objects.py). Use the current development root and run `uv run --locked python sections/06-object-oriented-python/031-classes-and-objects.py`. Predict what changes before you press Enter.

### Investigation

Why do two passes with the same number of rides behave independently?

In VS Code stop at `print("First:", first.remaining)` in module. Watch `first.remaining, second.remaining`. Compare the first hit with `(2, 3)`. The two remaining attributes belong to different instances. They can refer to the same initial integer without sharing a writable field.

## Optional depth

__init__ initializes an object that has already been created. It should return None. A second name bound to an existing pass is an alias, not another constructor call.

Experiment in a personal copy: Add a third name pointing to first and call board through it. Then try boarding at zero.

[Independent assignment](assignments/031/README.md) | [Primary reference](https://docs.python.org/3.14/tutorial/classes.html)

## Practice route

From the student root run `uv run --locked python sections/06-object-oriented-python/031-classes-and-objects.py`. Read the [brief](assignments/031/README.md), edit the [starter](assignments/031/starter/task.py) and run `uv run --locked python sections/06-object-oriented-python/assignments/031/tests/test_031.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/031/solution/task.py) and [walkthrough](assignments/031/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
