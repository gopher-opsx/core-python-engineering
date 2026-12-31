# 037 | Professional Object-Oriented Design

## Separate a calculation from an update

```text
amount   fee     net returns     account.balance
                                    0 initially
 100      4          96         -> deposit(96)
  50      2          48         -> deposit(48)
```

We can work out either net payment on its own. To tell somebody their balance, we also need to know what happened before this payment. Which part should keep that history?

### Check the prediction

```text
same account: 0 -> 96 -> 144
```

net returns a number without changing the account. Each successful deposit changes the running balance. The account retains the result, not a ledger of past payments.

**Try it independently.** What should a reward rule compute before the wallet changes?

## Essential skill

Keep a running balance on an instance. Keep a calculation that uses only its arguments in a plain function. Mutate after the invariant has been checked.

[Open the example](037-professional-oop.py). Use the current development root and run `uv run --locked python sections/06-object-oriented-python/037-professional-oop.py`. Predict what changes before you press Enter.

### Investigation

Why avoid a class just for subtracting a fee?

In VS Code stop at `print("Balance:", account.balance)` in module. Watch `account.balance`. Compare the first hit with `144`. The subtraction needs no history. A function exposes its inputs without requiring a second object to be created.

## Optional depth

A public dataclass field can be assigned directly. This sample protects deposits through the method but does not enforce a global balance invariant. Stronger guarantees require a narrower interface.

Experiment in a personal copy: Call deposit with zero on an existing account and inspect whether the old balance survives.

[Independent assignment](assignments/037/README.md) | [Primary reference](https://docs.python.org/3.14/faq/programming.html)

## Practice route

From the student root run `uv run --locked python sections/06-object-oriented-python/037-professional-oop.py`. Read the [brief](assignments/037/README.md), edit the [starter](assignments/037/starter/task.py) and run `uv run --locked python sections/06-object-oriented-python/assignments/037/tests/test_037.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/037/solution/task.py) and [walkthrough](assignments/037/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
