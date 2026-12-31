# Report inventory shortages

A shelf manager walks bins in order. Produce a picking list containing only the quantities needed to reach a minimum. Practise selection, arithmetic and building a fresh list. Use the supplied function shell. The loop and decision are supplied. Choose independent storage for the result, record each shortage and return the completed list after traversal. Keep the supplied control lines. The word return hands the finished list to the checker. See [the list guide](../../guide-013.md) for an optional preview.

## Your task
Complete restock in starter/task.py. Inputs are a list of nonnegative integer counts and a nonnegative minimum. Return a fresh list of positive shortages in visit order. Skip bins at or above target. Preserve duplicates and leave counts unchanged.

Example: restock([4, 0, 7, 4, 5], 5) returns [1, 5, 1]. An empty store or a fully stocked store yields []. Try another minimum too.

Hint: trace one bin at a time. If a bin disappears, check whether the input changed while you walked it. Optional challenge: report the sum of the shortages separately.

## Check your work
From this assignment folder run `uv run --locked python tests/test_restock.py`. An untouched starter should fail. Read the first failing check, inspect the values in the debugger, edit your file and repeat until you see `All checks passed`.

After trying, compare [the reference](solution/task.py) and [its reasoning](solution/README.md). Run `uv run --locked pytest -q tests/test_restock.py` to check the reference against the same criteria. Review the implementation choices yourself as well as the results.
