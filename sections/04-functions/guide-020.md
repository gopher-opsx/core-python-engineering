# Defining and Calling Functions

## Section 04 · Give each calculation a job

```text
020 inputs and returns -> 021 argument rules
022 retain a setting -> 023 pass a rule to another function
024 trace repeated calls -> 025 separate fee from total
                                  |
                           reusable order calculation
```

The project combines a line calculation with a supplied discount. First we'll follow the two calls that produce a teacher's total minutes.

## Two calls, two local workspaces

```text
call                start   finish   duration
elapsed(10, 45)       10      45       35  --> morning
elapsed(80, 95)       80      95       15  --> evening
```

Each row is a separate visit to the same function. When the second visit begins, the first answer already has a name outside the function. Where does the second answer go?

### Check the prediction

```text
caller: morning + evening = 35 + 15 -> Minutes: 50
```

Inspect the two stops at return. The caller keeps the results while each call has its own local names.

**Try it independently.** Which capacity and usage values should produce zero unused space?

## Essential

A parameter names an input inside a function. Calling with an argument binds it for that call. Return sends the result back. Falling off the end returns None.

Run [the short example](focus/elapsed.py) from the repository root with `uv run --locked python sections/04-functions/focus/elapsed.py`. Predict the result first. In VS Code break at `return duration` and inspect `start, finish, duration` before stepping. If the value surprises you, trace its inputs back one statement.

## Optional deeper study

Printing something is a visible effect. It does not automatically return that value. Use an early return when a special case is settled before the main calculation.

Try this in a personal copy: Change both start and finish by the same amount. Does the duration change?

[Full original demonstration](020-function-fundamentals.py) · [Independent task](assignments/020/README.md) · [Python 3.14 reference](https://docs.python.org/3.14/tutorial/controlflow.html#defining-functions)

## Practice route

From the student root run `uv run --locked python sections/04-functions/focus/elapsed.py`. Read the [brief](assignments/020/README.md), edit the [starter](assignments/020/starter/task.py) and run `uv run --locked python sections/04-functions/assignments/020/tests/test_020.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/020/solution/task.py) and [walkthrough](assignments/020/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
