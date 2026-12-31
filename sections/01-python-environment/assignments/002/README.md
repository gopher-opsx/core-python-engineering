# Cinema takings

A cinema records everyone who entered, including guests with free passes. Return takings for the paying visitors only. The third input is the number of guests already included in tickets. Assume valid counts. With seven visitors, two guests and a price of nine, the result is 45. Seven guests in a group of seven give zero.

## Your work

Open the [starter](starter/task.py). Only edit the calculation inside solve. The function header, default inputs, return types and display code are supplied for later lessons. The word return sends the result to the checker. Keep the indentation. Predict a second case where one input changes. Explain the difference before running the check.

## Verify

Open a terminal in `sections/01-python-environment/assignments/002` relative to the development root. Run `uv run --locked python tests/test_002.py`. This runs the supplied checks against your saved starter. Expect the unfinished starter to fail. If a check fails, read the last error and the input on the assertion line. Pause in solve with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Optional hint

The minus sign subtracts a count. Decide which two quantities have the same units before you multiply.

## After your attempt

Compare the [reference](solution/task.py) and [explanation](solution/README.md). From this same assignment directory run `uv run --locked pytest -q tests/test_002.py` to check the reference.
