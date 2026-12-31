# Validated Configuration and Error Reporting System

## Keep usable rows and report precise locations

```text
index    name     workers      required range 1 through 8
  0      " A "       2
  1      "B"         0
             accepted records  +  issue locations
```

The Worker model is supplied. Validate each row independently and collect every error location. Keep row numbering zero-based.

Check a batch of worker configurations and report safe diagnostics.

## Before you start

Use strict Pydantic models and specific exception handling. Open [the starter](starter/task.py). Use the prepared shell and imports. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Accept a list of objects with a nonblank trimmed name and strict integer workers from 1 through 8. Reject extra fields. Return valid records and pairs of zero-based row index and field name for every validation error in input order. Use `<row>` for an invalid object with no field location. Never include rejected values.

### Sample data and expected result

Rows with workers 2 and 0 keep the first and flag (1, "workers").

## Verify

Open a terminal in `sections/08-typing-errors-debugging/project` relative to the development root. Run `uv run --locked python tests/test_project.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in your implementation with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Inspect the two lists after a failed validation.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_project.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Group failures by field.
