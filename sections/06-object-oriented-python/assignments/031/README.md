# Reading progress

Create independent bookmarks with changing page numbers.

## Before you start

Classes, initialization and instance methods. Open [the starter](starter/task.py). Use the prepared shell and imports. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Implement Bookmark(page) and advance(). Each call moves one page. Keep the prepared adapter that makes two bookmarks and advances only the first.

### Sample data and expected result

solve(4) returns (5,4).

## Verify

Open a terminal in `sections/06-object-oriented-python/assignments/031` relative to the development root. Run `uv run --locked python tests/test_031.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in your implementation with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Inspect both page values after one method call.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_031.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Add a limit on the final page.
