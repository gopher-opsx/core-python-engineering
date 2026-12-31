# Repeat tickets

Count exact two uppercase ASCII letters followed by two ASCII digits. Return sorted codes seen twice or more. AA01 twice qualifies, AA01x never does.

### Example

AA01, AA01, AA01x and ZZ02 produce only AA01.

## Your work

Implement [solve](starter/task.py). The runner and fixture setup are supplied. Use collections.Counter and re.fullmatch and add any required imports. Choose the data structures and error paths. Sketch a second edge case before running [the checks](tests/test_053.py).

## Verification from the student repository root

Run `uv run --locked python sections/09-standard-library/assignments/053/tests/test_053.py`. Expect a placeholder failure first, then All checks passed. Stop before the return and compare the first failing input with your prediction. Avoid evaluating calls or consuming iterators in Watches.

## Pattern reference

[A-Z] matches one uppercase ASCII letter. [0-9] matches one ASCII digit. A following {2} repeats the preceding class twice. Use the fullmatch operation from the demonstration.

## Optional hint

Match the whole code before counting.

## After attempting

Compare [solution](solution/task.py) and [reasoning](solution/README.md). From the same root run `uv run --locked pytest -q sections/09-standard-library/assignments/053/tests/test_053.py` for the independent reference.


[Back to lesson 053](../../guide-053.md)
