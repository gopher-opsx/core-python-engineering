# 057 | Code Quality and Static Analysis

A guest arrives without a name on the signup sheet. A second guest typed three spaces. Both need a readable badge. Can the editor tell us that our fallback works for both?

## Which path produces a guest badge?

```text
name        is None?      after strip()
None           yes        skipped
"  "           no         ""
" Ada "        no         "Ada"
```

Two people can end up with the same badge for different reasons. One has no text at all. The other supplied spaces. Which one can safely reach a string method?

### Check the prediction

```text
None       -> early return         -> Guest
""         -> fallback after strip -> Guest
"Ada"      -> nonempty text        -> Ada
```

The guard narrows the type. The blank-name fallback enforces a separate display rule that the return type alone cannot express.

**Try it independently.** When should a roster omit a name instead of displaying Guest?

## Try the [prepared program](057-code-quality.py)

After lesson 056, use the current development tree. All commands here start at the student repository root in PowerShell or a POSIX shell. Run `uv sync --locked` once.

Which of the two anonymous guests reaches the strip operation?

```
uv run --locked python sections/10-professional-python/057-code-quality.py
```

```text
Guest
Guest
Ada
```

From the student root run `uv run --locked ruff check sections/10-professional-python`, `uv run --locked ruff format --check sections/10-professional-python` and `uv run --locked pyright sections/10-professional-python`.

## Investigate

sections/10-professional-python/057-code-quality.py, line 3 in badge, at `if name is None:`. Inspect `name`. Expect None → '  ' → ' Ada '. Watch the inputs in order. None leaves by the first return. The spaces reach strip and produce empty text. That's where the fallback after or matters. Ada follows the same route but has letters left after trimming. Three examples exercise two different ways of getting a guest badge.

Inspect existing values. Calling a method in a watch may repeat a write or consume an iterator.

## Beyond the example

Professional technique · From the student root run uv run --locked ruff check sections/10-professional-python and uv run --locked ruff format --check sections/10-professional-python. Then run uv run --locked pyright sections/10-professional-python. Inspect the configured targets in pyproject.toml. The repository-wide baseline separately tracks deliberate earlier failures.

Imagine removing the fallback after strip. Would the return type change? Which output would reveal the defect?

### Further reading

The earlier teaching examples have a reviewed baseline. Do not add a new professional-code finding to that list to make a failing check pass.



## Independent practice

Prepare a roster for printing. This time omit missing entries. Think about which input order and repeated names the printer should preserve.

Read the [requirements](assignments/057/README.md), edit the [starter](assignments/057/starter/task.py) and inspect the [checks](assignments/057/tests/test_057.py). Run `uv run --locked python sections/10-professional-python/assignments/057/tests/test_057.py`. Expect a failing check before your work and All checks passed afterwards. Then compare the [reference](assignments/057/solution/task.py) and [explanation](assignments/057/solution/README.md).

[Section project](../../capstone/README.md) · [Course index](../../README.md)
