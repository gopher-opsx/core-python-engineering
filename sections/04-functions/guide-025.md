# Design a function you can check in isolation

## The fee travels back before the total

```text
main --> quote(subtotal, free_at=5000, fee=400)
          | calls shipping_fee with the same values
          | receives charge
main <-- quote returns subtotal + charge
```

The inner function can tell us what delivery costs. It doesn't know what we'll print. Trace the answer back one step. Where do the goods and the delivery charge first appear together?

### Check the prediction

```text
subtotal    threshold met?    charge    total in cents
   4999           no            400          5399
   5000           yes             0          5000
      0    rejected before comparison -> ValueError
```

Stop inside shipping_fee on the comparison. The invalid subtotal never reaches that stop. main handles the exception instead of receiving a quote.

**Try it independently.** Where should an order-wide voucher be applied so it is deducted only once?

## Essential
Predict the results in [shipping](focus/shipping.py). Break on the threshold comparison. Inspect the inputs, then compare the returned fee for the two valid orders. The zero subtotal fails earlier. Keep currency units consistent.

A small contract names inputs, allowed values, result and failure. Here is a different example.

```python
def packs(items: int, *, size: int) -> int:
    if size <= 0 or items < 0:
        raise ValueError("Invalid package size or count")
    return (items + size - 1) // size
```

For size 4 try 0, 4 and 5 items. Expect 0, 1 and 2 packs. Reject a zero size. A return lets the caller use the count in another calculation. Printing inside the helper makes that harder.

## Optional
Try changing the shipping threshold via a caller in a personal copy. Would a separate policy function make sense for several discount rules? Read the [full assessment engine](025-professional-functions.py) for examples of passing behavior into a function. Check whether the same inputs still produce the same result after a previous call.

Try [the invoice assignment](assignments/025/README.md).

Run from the repository root with `uv run --locked python sections/04-functions/focus/shipping.py`.

## Practice route

From the student root run `uv run --locked python sections/04-functions/focus/shipping.py`. Read the [brief](assignments/025/README.md), edit the [starter](assignments/025/starter/task.py) and run `uv run --locked python sections/04-functions/assignments/025/tests/test_invoice.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/025/solution/task.py) and [walkthrough](assignments/025/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
