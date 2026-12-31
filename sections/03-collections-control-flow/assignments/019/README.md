# Prepare a sales export

Transform qualifying sales into uppercase buyer names while retaining the original data.

## Before you start

Use a list comprehension, tuple unpacking and a threshold. Open [the starter](starter/task.py). Keep the prepared function shell unless the task specifically asks you to change its signature. The checks supply sample calls. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Each pair contains a name and an integer amount. Return a new list of uppercase names for amounts at least the given minimum. Preserve order and repeat customers. Do not change the source.

### Sample data and expected result

solve([("jo",4),("li",7),("jo",8)], 7) returns ["LI","JO"].

## Verify

Open a terminal in `sections/03-collections-control-flow/assignments/019` relative to the development root. Run `uv run --locked python tests/test_019.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in solve with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Identify the source pair before choosing which field belongs in the output.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_019.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Build a separate set of unique buyers.
