# Trace a receipt

## Section 01 · How a saved file becomes a trustworthy result

```text
001 receipt 330.00 -> 002 which step produced it?
                             |
003 which interpreter? ------+---- 004 which locked environment?
                             |
005 run the report and compare intermediate values
```

The first project separates environment identity from version agreement. Begin by finding the extra thirty on a receipt.

## Where the extra thirty comes from

```text
main: price = 100.0    quantity = 3
                \        /
             calculate_total
             subtotal = 300.0
             tax      =  30.0
```

Follow the two amounts inside the calculation. One is the cost of the tickets. The other is the tax on that cost. What should we combine before we send one amount back to the caller?

### Check the prediction

```text
             total    = 330.0
                 | return
main: total = 330.0 --> print --> Total: 330.00
```

The two names total belong to different calls. Step over the addition before looking for the local result. The caller receives it on return.

**Try it independently.** Which intermediate amount would expose an incorrect tax rate?

## Essential
Start with [the ticket calculation](001-introduction-to-python.py). Follow the values from main to calculate_total and back. Multiply before adding tax. A return makes a value available to the caller. The final print chooses how it looks.

Before running, write three numbers on paper for price 100 and quantity 3. Label them subtotal, tax and total. In VS Code select Python: Debug Current File, break at `return total` and continue past entry. Compare the three values to your notes. If you expected 300, check which amount you used for tax.

## Try independently
Sketch the calculation for two tickets at 50. Compare your prediction with this check after trying: subtotal 100, tax 10, total 110. Once set up, try the change in a personal copy. Restore the original inputs before comparing with the course example.

## Optional
Formatting with .2f produces two fractional digits in the displayed text. It cannot guarantee exact decimal arithmetic. Investigate why a store might store cents as integers.

Run from the repository root with `uv run --locked python sections/01-python-environment/001-introduction-to-python.py`.
