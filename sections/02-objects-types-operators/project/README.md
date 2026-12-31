# Resource Usage and Pricing Calculator

## Price only the extra time

```text
account "studio"   raw "13" -> hours 13
included [==========] 10
extra                [===] 3  at 25 cents each
```

Implement the conversion, over-limit flag, calculation and formatted result in solve. The displayed account must be uppercase.

A studio rents rendering time in whole hours. Build an estimate that distinguishes the included allowance from paid use. Keep money in integer cents and present a readable account label.

## Before you start

Use int, arithmetic, comparisons, Boolean multiplication and an f-string. The shell and input names are ready. Open [the starter](starter/task.py). The function shell, imports, annotations and sample call are supplied wherever needed. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Convert hours from decimal text. Compute extra hours beyond the allowance. Multiply the difference by the Boolean over-limit flag to avoid negative charges, then by the price per hour. Report the uppercase account, cents and flag. All quantities are nonnegative.

### Sample data and expected result

solve("studio", "13", 10, 25) returns "STUDIO 75 cents over=True". At or below ten hours expect zero cents and over=False.

Run your saved program with `uv run --locked python starter/task.py` from the project folder to see the sample report. The driver and example data are supplied.

## Verify

Open a terminal in `sections/02-objects-types-operators/project` relative to the development root. Run `uv run --locked python tests/test_project.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in solve with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Pause before formatting and inspect hours, over and cents. Test equal usage and allowance. Which side owns equality?

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_project.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Add a second display in major currency units without changing the integer calculation.
