# Modular Command-Line Application

## Give the print command a reusable price

```text
task.py       receives "8" or a command argument
shop/
+-- settings.py   RATE = 5 cents per page
+-- prices.py     price(pages, rate) -> cents
```

Complete the pricing helper and solve. The supplied driver handles invalid arguments. Importing the module must stay quiet.

Build a print shop quote command. Separate the terminal, pricing rule and per-page configuration so another shop can reuse the calculation.

## Before you start

Modules, a main guard, input conversion and simple return values. The argument driver is supplied. Open [the starter](starter/task.py). Use the prepared shell and imports. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Complete shop/prices.py and task.py. Read the default cents per page from shop/settings.py. Compute a quote for nonnegative whole pages. Support a supplied rate in solve. The driver accepts a page count and defaults to eight. On negative or malformed input print Invalid pages and exit 2. Keep imports silent.

### Sample data and expected result

From the student root run `uv run --locked python sections/05-modules-packages/project/starter/task.py 8` after implementation. Expect Print 40 cents. solve("4",7) returns Print 28 cents.

## Verify

Open a terminal in `sections/05-modules-packages/project` relative to the development root. Run `uv run --locked python tests/test_project.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in your implementation with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Break before returning the label. Inspect the converted page count and the selected rate. Step into the price helper on a second run.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_project.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Allow a named paper size to select a second configured rate.


### Prepared error handling

The starter supplies reject(). Call it on an invalid case to stop the operation with ValueError. You choose the conditions and where to check them. The runner catches the error. The reference spells out the same raise directly with a specific message. Leave exception handling and type annotations as supplied until Section 08.
