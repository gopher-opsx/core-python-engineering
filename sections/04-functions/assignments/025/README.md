# Invoice a craft market order

The till accepts several order lines and one fixed voucher. Build two reusable functions that another program could call without reading terminal text. Practise contracts, validation and composition. Use functions, tuples, loops, integer arithmetic, keyword-only arguments and the demonstrated ValueError pattern.

## Your task
Complete starter/task.py. Assume integer inputs. line_total(price, units) returns cents for one line. Reject negative prices and nonpositive quantities with ValueError. Free items are valid. invoice(lines, *, voucher) must delegate each pair to line_total, add the charges and apply a nonnegative voucher once. Reject negative vouchers and propagate invalid lines even if the voucher covers the bill. Never charge below zero. Do not print or mutate the order.

Example: invoice([(125, 3), (50, 2)], voucher=75) returns 400. Empty orders and overpayment return 0 for valid vouchers.

Hint: inspect the subtotal before applying the voucher. If a bad line slips through, check early exits. Optional challenge: return a separate audit summary without changing either contract.

## Check your work
From this assignment folder run `uv run --locked python tests/test_invoice.py`. An untouched starter should fail. Read the first failing check, inspect the values in the debugger, edit your file and repeat until you see `All checks passed`.

After trying, compare [the reference](solution/task.py) and [its reasoning](solution/README.md). Run `uv run --locked pytest -q tests/test_invoice.py` to check the reference against the same criteria. Review the implementation choices yourself as well as the results.


### Prepared error handling

The starter supplies reject(). Call it on an invalid case to stop the operation with ValueError. You choose the conditions and where to check them. The runner catches the error. The reference spells out the same raise directly with a specific message. Leave exception handling and type annotations as supplied until Section 08.
