# 026 | Modules and the Python Import System

## Section 05 · Follow a call across files

```text
026 share a module -> 027 expose a package name
028 launch only on direct execution
029 check installed versions against the lock
030 caller -> conversion -> reusable rule
```

The print-shop project separates its price, settings and terminal driver. We'll start with two imports of one fare module.

## Two imports, one module in this process

```text
import fare_rules       -> load fare_rules.py -> Loading fares
import fare_rules as second
```

The second import asks for the same module under a different local name. If the setup ran again, we'd see another loading message. What else could we check besides counting messages?

### Check the prediction

```text
fare_rules ---+
              +--> same module in sys.modules
second -------+    rate = 4    cost(riders)
                               second.cost(3) -> 12
```

The identity comparison confirms reuse within this run. Starting a fresh interpreter starts with a different import cache.

**Try it independently.** Which imported name provides rounding up for a partial day?

## Essential skill

A module is a namespace with initialization code. An import normally binds an existing module from sys.modules or loads one and runs its top level.

[Open the example](026-modules-and-imports.py). Use the current development root and run `uv run --locked python sections/05-modules-packages/026-modules-and-imports.py`. Predict what changes before you press Enter.

### Investigation

Did the alias allocate another copy of the rate?

In VS Code stop at `print("Same module:", fare_rules is second)` in module. Watch `fare_rules is second, fare_rules.rate`. Compare the first hit with `(True, 4)`. Both names point to one module. Changing an attribute through one name would be visible through the other.

## Optional depth

Discovery depends on the import search path. A local file can hide a library with the same name. Check __file__ when available. A circular import can expose a partly initialized module.

Experiment in a personal copy: Inspect the fare module before and after a second ordinary import, then restart the program.

[Independent assignment](assignments/026/README.md) | [Primary reference](https://docs.python.org/3.14/tutorial/modules.html)

## Practice route

From the student root run `uv run --locked python sections/05-modules-packages/026-modules-and-imports.py`. Read the [brief](assignments/026/README.md), edit the [starter](assignments/026/starter/task.py) and run `uv run --locked python sections/05-modules-packages/assignments/026/tests/test_026.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/026/solution/task.py) and [walkthrough](assignments/026/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
