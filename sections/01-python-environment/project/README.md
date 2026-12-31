# Python Environment Diagnostic Utility

## Read two independent signals

```text
prepared input              decision you make
current, base       ------> isolated?
running, requested  ------> match?
path + running + both flags -> supplied summary
```

The driver supplies actual interpreter values. Edit the comparisons in solve and leave summary and the imports intact.

A workshop tutor needs a reproducible report before class. Practise launching a prepared program, identifying its interpreter and checking the active environment.

## Before you start

Reuse the supplied imports, formatting helper and main block. Edit only the two comparisons and return the prepared summary. Open [the starter](starter/task.py). The function shell, imports, annotations and sample call are supplied wherever needed. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Report the executable and actual Python version. Compute isolation from the prefixes and exact agreement with the requested version. Keep the helper labels. Test both a matching environment and a mismatched one.

### Sample data and expected result

Sample inputs are lab/python, 3.14.7, lab, system and 3.14.7. Expect lab/python 3.14.7 isolated=True match=True. Running task.py uses real machine values, so the path and flags may vary.

Run your saved program with `uv run --locked python starter/task.py` from the project folder to see the sample report. The driver and example data are supplied.

## Verify

Open a terminal in `sections/01-python-environment/project` relative to the development root. Run `uv run --locked python tests/test_project.py`. This runs the supplied checks against your saved starter. A failed assertion is expected before implementation. If a check fails, read the last error and the input on the assertion line. Pause in solve with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Break at the call to summary. Inspect current, base, running and requested. Step into summary and compare the returned flags against the interpreter selected in VS Code.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_project.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Add a label for the workshop name using the supplied format.
