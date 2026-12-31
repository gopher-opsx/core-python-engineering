# Numeric Types and Arithmetic

## Two ways to represent tenths

```text
float inputs                  Decimal inputs from text
0.1 and 0.2                   "0.1" and "0.2"
binary approximations         decimal tenths
```

Both columns ask for the same sum. They start by storing the numbers differently. A tenth fits exactly in one column. In the other, the computer has to choose a nearby value.

### Check the prediction

```text
estimate                      exact
0.30000000000000004           Decimal("0.3")
estimate == 0.3 -> False      printed as 0.3
```

The displayed float is the result of this particular addition. Constructing Decimal from text avoids starting with an already rounded float.

**Try it independently.** For packing whole samples, what should happen to a remainder?

## Whole groups and leftovers

```text
17 items, 5 spaces per box
[*****] [*****] [*****] **        3 full boxes, 2 left
17 / 5 = 3.4     17 // 5 = 3      17 % 5 = 2
```

This hand calculation prepares the rack assignment. The money program demonstrates the separate question of how to represent tenths.

## Essential

An int counts whole units. Binary floats approximate many decimal fractions. Create Decimal values from the original text when decimal semantics matter. Decimal("0.1") retains the requested tenth.

Run [the short example](focus/money.py) from the repository root with `uv run --locked python sections/02-objects-types-operators/focus/money.py`. Predict the result first. In VS Code break at `print("Exact:", exact)` and inspect `exact` before stepping. If the value surprises you, trace its inputs back one statement.

In arithmetic True acts like 1 and False like 0. For example, 8 * False gives 0. Use 17 // 5 for full boxes and 17 % 5 for the two remaining items.

## Optional deeper study

Decimal arithmetic has a precision context too. Define rounding at the point your business rule requires it. A formatted number is text. For continuous measurements choose a meaningful tolerance.

Try this in a personal copy: Compare Decimal("0.1") with Decimal(0.1) and explain where the extra digits came from.

[Full original demonstration](007-numeric-types.py) · [Independent task](assignments/007/README.md) · [Python 3.14 reference](https://docs.python.org/3.14/library/decimal.html)

## Practice route

From the student root run `uv run --locked python sections/02-objects-types-operators/focus/money.py`. Read the [brief](assignments/007/README.md), edit the [starter](assignments/007/starter/task.py) and run `uv run --locked python sections/02-objects-types-operators/assignments/007/tests/test_007.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/007/solution/task.py) and [walkthrough](assignments/007/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
