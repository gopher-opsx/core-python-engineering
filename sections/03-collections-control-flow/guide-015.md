# Dictionaries and Mapping Operations

## Resolve each key separately

```text
key       defaults     request
copies       1            0
paper       "A4"          -
tray          -           -
```

For each row, look for a value in the request first. If you find a zero, you've found an answer. Only a missing key sends us looking elsewhere.

### Check the prediction

```text
{**defaults, **request} -> job = {"copies": 0, "paper": "A4"}
job.get("tray", "auto") -> "auto"    job still has two keys
```

The later expansion wins for duplicate keys. The default in get supplies a result without inserting a tray setting.

**Try it independently.** Which travel preferences should override a default even when falsey?

## Essential

Merge flat dictionaries with {**defaults, **request}. Later entries win, even for zero or False. A missing key differs from a key whose stored value is None.

Run [the short example](focus/settings.py) from the repository root with `uv run --locked python sections/03-collections-control-flow/focus/settings.py`. Predict the result first. In VS Code break at `print("Copies:", job["copies"])` and inspect `job` before stepping. If the value surprises you, trace its inputs back one statement.

## Optional deeper study

Keys must be hashable. A list used as a key raises TypeError. The interpreter may mention both the dictionary key and the unhashable list. Use a tuple of hashable parts for a composite key.

Try this in a personal copy: Remove the copies override in a personal copy, then explicitly set copies to zero. Compare both runs.

[Full original demonstration](015-dictionaries.py) · [Independent task](assignments/015/README.md) · [Python 3.14 reference](https://docs.python.org/3.14/library/stdtypes.html)

## Practice route

From the student root run `uv run --locked python sections/03-collections-control-flow/focus/settings.py`. Read the [brief](assignments/015/README.md), edit the [starter](assignments/015/starter/task.py) and run `uv run --locked python sections/03-collections-control-flow/assignments/015/tests/test_015.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/015/solution/task.py) and [walkthrough](assignments/015/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
