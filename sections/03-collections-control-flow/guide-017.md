# Conditional Statements and Pattern Matching

## One ticket needs two decisions

```text
hours = 48                     category = "billing"
  >= 48? yes -> urgent           billing -> accounts
          no                     other   -> general
          |
  >= 24? yes -> review
          no -> normal
```

Forty-eight hours also meets the lower threshold. We need the first matching rule to win. The destination is a separate decision, so we still have to read the category.

### Check the prediction

```text
priority = "urgent"            desk = "accounts"
```

The if chain stops on its first match. The match statement runs independently and selects the desk.

**Try it independently.** Pick a delivery right on a threshold and explain which branch wins.

## Essential

Use an ordered if chain for ranges. Test the highest threshold first if several lower bounds overlap. Match chooses the first matching pattern. A quoted word matches a literal and the wildcard handles the remaining cases.

Run [the short example](focus/routing.py) from the repository root with `uv run --locked python sections/03-collections-control-flow/focus/routing.py`. Predict the result first. In VS Code break at `print("Desk:", desk)` and inspect `desk` before stepping. If the value surprises you, trace its inputs back one statement.

## Optional deeper study

An unquoted name in a pattern may capture the input instead of comparing it. A guard can add a condition after a pattern matches. A branch can hide another branch if the broader case appears first.

Try this in a personal copy: Try an unknown category and an urgent billing case separately. Which decision changes?

[Full original demonstration](017-conditions-pattern-matching.py) · [Independent task](assignments/017/README.md) · [Python 3.14 reference](https://docs.python.org/3.14/tutorial/controlflow.html)

## Practice route

From the student root run `uv run --locked python sections/03-collections-control-flow/focus/routing.py`. Read the [brief](assignments/017/README.md), edit the [starter](assignments/017/starter/task.py) and run `uv run --locked python sections/03-collections-control-flow/assignments/017/tests/test_017.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/017/solution/task.py) and [walkthrough](assignments/017/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
