# 049 | Debugging Python with VS Code and pdb

A prepaid card shows a negative balance after one purchase. The receipt has the right price. Before we blame subtraction, let's find out whether this purchase was ever affordable.

## The condition is evaluated before the return

```text
charge(total=12, amount=15)
    debugger question     amount > total  -> True
    program expression    total - amount  -> ?
```

The top line asks a question. The bottom line calculates an answer for the caller. We can know whether this purchase exceeds the balance before Python performs the subtraction.

### Check the prediction

```text
ordinary call        returns -3 -> remaining -3
session.runcall      second call, same arguments
  pdb prints comparison to log -> over limit True
```

There are two calls in the file. The second uses scripted pdb input. An editor watch is a separate evaluation and does not change the result.

**Try it independently.** Trace a valid refund after a negative entry. What should the balance be?

## Try the [prepared program](049-professional-debugging.py)

After lesson 048, use the current development tree. All commands here start at the student repository root in PowerShell or a POSIX shell. Run `uv sync --locked` once.

Was the card already over its limit before the subtraction ran, or was the purchase larger than the available balance?

```
uv run --locked python sections/08-typing-errors-debugging/049-professional-debugging.py
```

```text
remaining -3
over limit True
```

Run the scripted pdb session without F5 first. For VS Code stop at the first charge call and end the run before the scripted debugger starts.

## Investigate

sections/08-typing-errors-debugging/049-professional-debugging.py, line 6 in charge, at `return total - amount`. Inspect `amount > total`. Expect True. We start with twelve and the purchase costs fifteen. The comparison is true before we return. The negative three is consistent with those inputs. Now we have a design question. Should the caller reject the purchase, or does this card allow an overdraft? The debugger can show us the amounts. We need the business rule to choose the fix.

Inspect existing values. Calling a method in a watch may repeat a write or consume an iterator.

## Beyond the example

Professional technique · Use a conditional breakpoint to select a case. Select a caller frame to inspect the origin of arguments. In pdb, where shows the stack, up selects a caller, down returns and p evaluates an expression. Expressions execute real Python. A logpoint that calls a method can change the run.

For a card with fifteen and a price of fifteen, would this conditional breakpoint trigger? Explain the difference between greater than and greater than or equal.

### Further reading

The supplied launch profile sets the working directory to the student root. A Debug Console expression runs in the selected frame. Python's breakpoint() normally enters pdb unless configured otherwise. Use it only in a disposable copy. Avoid simultaneous editor and pdb trace sessions.



## Independent practice

Inspect the refund loop. Stop on the first negative amount and compare the running balance on either side of that iteration.

Read the [requirements](assignments/049/README.md), edit the [starter](assignments/049/starter/task.py) and inspect the [checks](assignments/049/tests/test_049.py). Run `uv run --locked python sections/08-typing-errors-debugging/assignments/049/tests/test_049.py`. Expect a failing check before your work and All checks passed afterwards. Then compare the [reference](assignments/049/solution/task.py) and [explanation](assignments/049/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
