# Modular Business Order Processing Engine

## Apply a rule to the whole order

```text
lines in cents   (350, 2)   (100, 1)
                       \     /
                       subtotal
                          |
caller supplies discount(amount) -> deduction
```

Implement line_cost and solve. Reject invalid lines and invalid deductions. The sample caller supplies the ten percent rule.

A catering business prices event orders and chooses a discount policy for each customer. Build a reusable calculation with independently testable responsibilities.

## Before you start

Use small functions, a callback, validation and integer cents. Type annotations and sample policy are provided. Open [the starter](starter/task.py). The function shell, imports, annotations and sample call are supplied wherever needed. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Implement line_cost for nonnegative prices and positive quantities. Reject invalid lines with ValueError. In solve sum the lines, call the supplied keyword-only discount once on the subtotal, reject deductions outside zero through subtotal with ValueError and return the net cents. An empty order with zero discount costs zero. Preserve inputs.

### Sample data and expected result

For [(350,2),(100,1)] the subtotal is 800. A discount of one tenth rounded down gives a result of 720. A discount of zero returns 800.

Run your saved program with `uv run --locked python starter/task.py` from the project folder to see the sample report. The driver and example data are supplied.

## Verify

Open a terminal in `sections/04-functions/project` relative to the development root. Run `uv run --locked python tests/test_project.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in solve with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Break before validating the deduction. Inspect subtotal and deduction. Step into the policy on a second run and compare the result with the net amount.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_project.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Add a second named policy with a minimum order threshold.


### Prepared error handling

The starter supplies reject(). Call it on an invalid case to stop the operation with ValueError. You choose the conditions and where to check them. The runner catches the error. The reference spells out the same raise directly with a specific message. Leave exception handling and type annotations as supplied until Section 08.
