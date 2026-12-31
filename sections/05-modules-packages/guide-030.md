# 030 | Professional Project Architecture

## Where text becomes hours

```text
030-project-architecture.py   main()
    | estimate("6", 12)
    v
shift_app/service.py          raw = "6" -> int(raw) = 6
    | pay(6, 12)
    v
shift_app/domain.py           hours * rate
```

We receive a piece of text, need a number for the calculation and finally want a readable message. Which of those jobs would still be necessary if the hours came from a different screen?

### Check the prediction

```text
pay returns 72 -> amount
estimate returns "Estimate: 72 credits" -> report
main prints report
```

The pricing rule takes integers. The service owns conversion and formatting. At the print stop the inner calls have already returned.

**Try it independently.** Which part of a shuttle quote should still work without the terminal?

## Essential skill

A boundary converts external input. A domain function makes the business decision. A service coordinates those pieces. Start with the fewest useful boundaries.

[Open the example](030-project-architecture.py). Use the current development root and run `uv run --locked python sections/05-modules-packages/030-project-architecture.py`. Predict what changes before you press Enter.

### Investigation

Why keep the rate out of the calculation module's global state?

In VS Code stop at `print(report)` in main. Watch `report`. Compare the first hit with `'Estimate: 72 credits'`. Passing the value explicitly allows independent callers and tests to choose different policies.

## Optional depth

A src layout helps distinguish installed imports from imports that happen to work in a checkout. Keep dependencies pointing toward business rules. Avoid a settings module that reads the world at import time.

Experiment in a personal copy: Replace the terminal caller with a second caller using another rate. Check which files need edits.

[Independent assignment](assignments/030/README.md) | [Primary reference](https://docs.python.org/3.14/tutorial/modules.html#packages)

## Practice route

From the student root run `uv run --locked python sections/05-modules-packages/030-project-architecture.py`. Read the [brief](assignments/030/README.md), edit the [starter](assignments/030/starter/task.py) and run `uv run --locked python sections/05-modules-packages/assignments/030/tests/test_030.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/030/solution/task.py) and [walkthrough](assignments/030/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
