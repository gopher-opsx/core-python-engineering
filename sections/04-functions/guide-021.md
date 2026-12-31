# Advanced Function Arguments

## How the call fills the parameter slots

```text
sheets(pages, /, *, copies=1)
          ^            ^
       position      name or default
```

The slash and star are signposts. Nobody passes a value into either one. Put eight in the first slot. If the caller says nothing about copies, how can we still do the multiplication?

### Check the prediction

```text
call                  pages   copies   result
sheets(8)               8        1       8
sheets(8, copies=3)     8        3      24
```

Annotations are omitted here. The slash makes pages positional-only. The star makes copies keyword-only. Its default supplies the missing value.

**Try it independently.** Which booking input should be supplied by name?

## Essential

A slash ends the positional-only part. A bare star starts keyword-only parameters. A default affects whether an argument can be omitted, independently of how it is passed.

Run [the short example](focus/options.py) from the repository root with `uv run --locked python sections/04-functions/focus/options.py`. Predict the result first. In VS Code break at `return copies * pages` and inspect `pages, copies` before stepping. If the value surprises you, trace its inputs back one statement.

## Optional deeper study

After `*args` the following ordinary parameters are also keyword-only. Required keyword-only parameters may follow defaulted ones. `**kwargs` collects additional named arguments. Defaults are evaluated at definition time.

Try this in a personal copy: Inspect a signature with defaulted copies and required paper after the star. Try omitting paper in a personal copy.

[Full original demonstration](021-advanced-arguments.py) · [Independent task](assignments/021/README.md) · [Python 3.14 reference](https://docs.python.org/3.14/tutorial/controlflow.html#keyword-only-arguments)

## Practice route

From the student root run `uv run --locked python sections/04-functions/focus/options.py`. Read the [brief](assignments/021/README.md), edit the [starter](assignments/021/starter/task.py) and run `uv run --locked python sections/04-functions/assignments/021/tests/test_021.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/021/solution/task.py) and [walkthrough](assignments/021/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
