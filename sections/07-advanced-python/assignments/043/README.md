# Trim fields

Share normalization across two contact attributes.

## Before you start

Use data descriptors and per-instance storage. Open [the starter](starter/task.py). Use the prepared shell and imports. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Expose name and city through separate descriptor instances. Strip whitespace on every write. Return the descriptor on class access.

### Sample data and expected result

Writing spaced Lima returns Lima.

## Verify

Open a terminal in `sections/07-advanced-python/assignments/043` relative to the development root. Run `uv run --locked python tests/test_043.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in your implementation with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Derive private keys from field names.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_043.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Reject blank fields.
