# Reading goal tracker

Report cumulative reading progress. Pages counts only today's work. Previous counts earlier pages towards the same positive goal. Return the percentage completed, preserving fractional progress and any excess. Three today and two earlier towards eight give 62.5. Twelve today and none earlier towards ten give 120.0.

## Your work

Open the [starter](starter/task.py). Only edit the calculation inside solve. The function header, default inputs, return types and display code are supplied for later lessons. The word return sends the result to the checker. Keep the indentation. Predict a second case where one input changes. Explain the difference before running the check.

## Verify

Open a terminal in `sections/01-python-environment/assignments/005` relative to the development root. Run `uv run --locked python tests/test_005.py`. This runs the supplied checks against your saved starter. Expect the unfinished starter to fail. If a check fails, read the last error and the input on the assertion line. Pause in solve with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Optional hint

Combine page counts before converting to a percentage. The goal stays fixed.

## After your attempt

Compare the [reference](solution/task.py) and [explanation](solution/README.md). From this same assignment directory run `uv run --locked pytest -q tests/test_005.py` to check the reference.
