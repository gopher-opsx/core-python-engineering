# Python Operators and Expressions

## Which condition controls admission?

```text
hour = 18 -> open_now = False
ticket = False                 guest = True

loose      (open_now and ticket) or guest
allowed     open_now and (ticket or guest)
```

In the first rule a guest has a way around the opening check. In the second rule everyone faces that check first. Follow the visitor arriving at six in the evening.

### Check the prediction

```text
loose      False or True -> True
allowed    False and ... -> False  (right side skipped)
```

The parentheses change which alternatives the time restriction governs. With a false left operand, and skips its right operand.

**Try it independently.** Check the first closed hour before considering account status.

## Essential

Comparisons bind before and, which binds before or. Group exceptions explicitly. In a chained comparison such as 9 <= hour < 17 the hour must satisfy both bounds.

Run [the short example](focus/admission.py) from the repository root with `uv run --locked python sections/02-objects-types-operators/focus/admission.py`. Predict the result first. In VS Code break at `print("Policy:", allowed)` and inspect `allowed` before stepping. If the value surprises you, trace its inputs back one statement.

## Optional deeper study

Short circuit evaluation can avoid unnecessary work. With and, a falsy first operand stops evaluation. With or a truthy first operand stops it. Bitwise operators are a different family.

Try this in a personal copy: Try an expired pass at noon and compare the grouped and ungrouped rules.

[Full original demonstration](010-operators-expressions.py) · [Independent task](assignments/010/README.md) · [Python 3.14 reference](https://docs.python.org/3.14/reference/expressions.html)

## Practice route

From the student root run `uv run --locked python sections/02-objects-types-operators/focus/admission.py`. Read the [brief](assignments/010/README.md), edit the [starter](assignments/010/starter/task.py) and run `uv run --locked python sections/02-objects-types-operators/assignments/010/tests/test_010.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/010/solution/task.py) and [walkthrough](assignments/010/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
