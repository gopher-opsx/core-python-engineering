# 033 | Encapsulation and Properties

## A rejected write leaves the old level

```text
Speaker(4)      -> setter(4)  -> in range -> _level = 4
speaker.level = 11
                -> setter(11) -> out of range
```

Both requests reach the same gate. Only one gets as far as the stored number. If the second request fails, do we need to put the old value back?

### Check the prediction

```text
                 ValueError -> handler prints Rejected
speaker.level -> getter reads _level -> Retained: 4
```

The setter validates before writing. Reading the retained level shows why no rollback is needed here.

**Try it independently.** If an update fails, what should the original booking still report?

## Essential skill

A property lets callers read or assign an attribute while a method enforces the rule. The public level delegates to a separate storage name.

[Open the example](033-encapsulation-properties.py). Use the current development root and run `uv run --locked python sections/06-object-oriented-python/033-encapsulation-properties.py`. Predict what changes before you press Enter.

### Investigation

Why call the setter during initialization?

In VS Code stop at `print("Retained:", speaker.level)` in module. Watch `speaker.level`. Compare the first hit with `4`. Otherwise a newly created object could start in a state that later edits are forbidden to produce.

## Optional depth

A leading underscore communicates internal use. It is not an access barrier. A setter that writes self.level instead of self._level calls itself again. Avoid surprising I/O in properties.

Experiment in a personal copy: Try both endpoints and an invalid initial level. Examine whether an invalid update destroys an earlier valid setting.

[Independent assignment](assignments/033/README.md) | [Primary reference](https://docs.python.org/3.14/library/functions.html#property)

## Practice route

From the student root run `uv run --locked python sections/06-object-oriented-python/033-encapsulation-properties.py`. Read the [brief](assignments/033/README.md), edit the [starter](assignments/033/starter/task.py) and run `uv run --locked python sections/06-object-oriented-python/assignments/033/tests/test_033.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/033/solution/task.py) and [walkthrough](assignments/033/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
