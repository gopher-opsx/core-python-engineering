# Boolean Values, None and Truthiness

## A real zero and a missing setting

```text
                     limit = 0
                 /       |        \
       is not None   bool(limit)   limit or 10
```

There is a value in the setting. Someone deliberately put zero there. We can ask whether a value was supplied, or whether Python treats it as true. Would you expect those questions to agree?

### Check the prediction

```text
configured = True       False          10
present                falsey      fallback chosen
```

The fallback loses a deliberate zero. Use an explicit absence check when zero is a valid choice.

**Try it independently.** Can zero be a submitted survey answer?

## Essential

A count of zero is a real count. Use value is not None to test presence and bool(value) to ask about truth. Zero, None and empty text are all falsy.

Run [the short example](focus/presence.py) from the repository root with `uv run --locked python sections/02-objects-types-operators/focus/presence.py`. Predict the result first. In VS Code break at `print("Is configured:", configured)` and inspect `configured` before stepping. If the value surprises you, trace its inputs back one statement.

## Optional deeper study

The expression value or fallback discards legitimate zero values. It returns an operand and can change the result type. A nonempty string such as "False" is truthy.

Try this in a personal copy: Compare a blank string, a single space and None. Which ones represent an explicit entry?

[Full original demonstration](009-boolean-none-truthiness.py) · [Independent task](assignments/009/README.md) · [Python 3.14 reference](https://docs.python.org/3.14/library/stdtypes.html)

## Practice route

From the student root run `uv run --locked python sections/02-objects-types-operators/focus/presence.py`. Read the [brief](assignments/009/README.md), edit the [starter](assignments/009/starter/task.py) and run `uv run --locked python sections/02-objects-types-operators/assignments/009/tests/test_009.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/009/solution/task.py) and [walkthrough](assignments/009/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
