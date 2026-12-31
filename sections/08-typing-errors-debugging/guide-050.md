# 050 | Investigating and Fixing Application Failures

A dashboard works every day until the first morning with no readings. It fails before it can show the empty chart. A tempting fix is to display zero. What would that tell somebody who relies on the chart?

## Where an empty day should be handled

```text
failure sample: mean([]) -> sum([]) / len([]) -> 0 / 0
last traceback frame: mean        ZeroDivisionError
```

The last stack frame gives us the location of the division. It can't tell us what an empty day should mean to the person reading the report. Where could we make that decision before a division is attempted?

### Check the prediction

```text
report(values)
   empty     []     -> None    (mean skipped)
   nonempty  [0]    -> mean -> 0.0
             [2, 4] -> mean -> 3.0
```

The direct failure is caught in the prepared experiment. report tests whether the list has elements. A list containing zero is still nonempty.

**Try it independently.** Would starting a peak at zero work for entirely negative measurements?

## Try the [prepared program](050-application-troubleshooting.py)

After lesson 049, use the current development tree. All commands here start at the student repository root in PowerShell or a POSIX shell. Run `uv sync --locked` once.

Which function actually failed, and which function has enough context to choose what the screen should show?

```
uv run --locked python sections/08-typing-errors-debugging/050-application-troubleshooting.py
```

```text
mean ZeroDivisionError (values)
None 0.0 3.0
```



## Investigate

sections/08-typing-errors-debugging/050-application-troubleshooting.py, line 17 in <module>, at `print(frame.name, type(error).__name__, inspect.signature(mean))`. Inspect `frame.name`. Expect 'mean'. The last frame names mean. That locates the calculation. The signature tells us the argument name, but it doesn't say what an empty day means. That's a decision for report. Look at the guard there. It leaves the calculation alone for a populated list and gives the display a separate missing value for an empty one.

Inspect existing values. Calling a method in a watch may repeat a write or consume an iterator.

## Beyond the example

Essential · Reproduce, minimize, locate the failing operation, identify the caller's contract and keep the smallest failing case as a regression check. traceback.extract_tb records locations. inspect.signature describes the callable. Neither establishes domain policy.

Write down the outcomes for an empty day, a zero day and a normal day before comparing them with the program.

### Further reading

The prepared failure is intentional. Enable a raised-exception stop to inspect values before the handler. Keep that separate from the ordinary run where the exception is handled.



## Independent practice

Investigate the highest reading on a day when every observation is below zero. An invented starting value can quietly win the comparison.

Read the [requirements](assignments/050/README.md), edit the [starter](assignments/050/starter/task.py) and inspect the [checks](assignments/050/tests/test_050.py). Run `uv run --locked python sections/08-typing-errors-debugging/assignments/050/tests/test_050.py`. Expect a failing check before your work and All checks passed afterwards. Then compare the [reference](assignments/050/solution/task.py) and [explanation](assignments/050/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
