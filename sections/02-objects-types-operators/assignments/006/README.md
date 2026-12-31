# Keep a live cart and a receipt

Two checkout screens share one basket. The printed receipt must survive later edits. Practise binding names, comparing values and checking identity. You need only assignment, is, ==, copy() and append() from the playlist example.

## Your task
Edit starter/task.py. With cart initially containing tea and rice, define display as a live view and receipt as a separate snapshot before the supplied soap addition. After it, compute same_screen by identity and unchanged by comparing the receipt to its initial contents. Keep all four names available.

For this input the display must contain tea, rice and soap in order. The receipt must contain tea and rice only. Both checks must be True. A later addition must still reach the display only.

Hint: pause before the customer action. If both screens have identical contents, which comparison tells you whether they will stay in sync? Optional challenge: rebind display after checkout and predict the effect on cart.

## Check your work
From this assignment folder run `uv run --locked python tests/test_cart.py`. An untouched starter should fail. Read the first failing check, inspect the values in the debugger, edit your file and repeat until you see `All checks passed`.

After trying, compare [the reference](solution/task.py) and [its reasoning](solution/README.md). Run `uv run --locked pytest -q tests/test_cart.py` to check the reference against the same criteria. Review the implementation choices yourself as well as the results.
