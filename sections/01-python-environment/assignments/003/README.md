# Support desk interpreter check

Check two things independently. Is the current prefix different from the base prefix? Is it the expected workshop location? Return those two answers in that order. A different virtual environment is still isolated. For work, system, training expect (True, False). For base, base, base expect (False, True).

## Your work

Open the [starter](starter/task.py). Only edit the calculation inside solve. The function header, default inputs, return types and display code are supplied for later lessons. The word return sends the result to the checker. Keep the indentation. Predict a second case where one input changes. Explain the difference before running the check.

## Verify

Open a terminal in `sections/01-python-environment/assignments/003` relative to the development root. Run `uv run --locked python tests/test_003.py`. This runs the supplied checks against your saved starter. Expect the unfinished starter to fail. If a check fails, read the last error and the input on the assertion line. Pause in solve with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Optional hint

Use != for different and == for equal. The prepared return combines your independent decisions.

## After your attempt

Compare the [reference](solution/task.py) and [explanation](solution/README.md). From this same assignment directory run `uv run --locked pytest -q tests/test_003.py` to check the reference.
