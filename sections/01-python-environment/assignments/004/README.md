# Check a training workstation

A terminal and an editor report versions for the same workstation. Return two flags in order. Does the terminal version match the pin? Does the editor agree with the terminal? Compare complete strings. For pin 3.14.7, terminal 3.14.7 and editor 3.14.6 expect (True, False). If both run 3.14.6 against 3.14.7 expect (False, True).

## Your work

Open the [starter](starter/task.py). Only edit the calculation inside solve. The function header, default inputs, return types and display code are supplied for later lessons. The word return sends the result to the checker. Keep the indentation. Predict a second case where one input changes. Explain the difference before running the check.

## Verify

Open a terminal in `sections/01-python-environment/assignments/004` relative to the development root. Run `uv run --locked python tests/test_004.py`. This runs the supplied checks against your saved starter. Expect the unfinished starter to fail. If a check fails, read the last error and the input on the assertion line. Pause in solve with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Optional hint

Agreement between tools can hide a shared version mismatch. Compare each pair separately.

## After your attempt

Compare the [reference](solution/task.py) and [explanation](solution/README.md). From this same assignment directory run `uv run --locked pytest -q tests/test_004.py` to check the reference.
