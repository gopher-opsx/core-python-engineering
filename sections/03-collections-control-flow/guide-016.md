# Sets and Frozen Sets

## Attendance by membership

```text
scans: Bo, Bo, Kai, Sol -> arrived has three members

booked only     booked AND arrived     arrived only
    Ari               Bo, Kai              Sol
```

Bo scanned twice but occupies just one place in the middle. Start on the booking side and remove everyone in the overlap. Who's left? Now try starting on the other side.

### Check the prediction

```text
missing = booked - arrived       -> ["Ari"] after sorting
walk_ins = arrived - booked      -> ["Sol"] after sorting
sorted(booked & arrived)         -> ["Bo", "Kai"]
```

The regions show membership. Their positions do not imply set order. Sorting is a separate presentation step.

**Try it independently.** Reverse the two kit sets. Which reported items switch sides?

## Essential

For sets A and B, A - B keeps members found only in A. A & B gives shared members. Use set() for an empty set. {} creates a dictionary. A sorted display of an empty set is [].

Run [the short example](focus/attendance.py) from the repository root with `uv run --locked python sections/03-collections-control-flow/focus/attendance.py`. Predict the result first. In VS Code break at `print("Missing:", sorted(missing))` and inspect `missing` before stepping. If the value surprises you, trace its inputs back one statement.

## Optional deeper study

A list cannot be a set element because it is unhashable. Expect TypeError with wording that can vary. A frozenset of hashable elements can represent an unordered group inside another set.

Try this in a personal copy: Try identical guest and booking data. Compare the actual missing set with its sorted display.

[Full original demonstration](016-sets.py) · [Independent task](assignments/016/README.md) · [Python 3.14 reference](https://docs.python.org/3.14/library/stdtypes.html)

## Practice route

From the student root run `uv run --locked python sections/03-collections-control-flow/focus/attendance.py`. Read the [brief](assignments/016/README.md), edit the [starter](assignments/016/starter/task.py) and run `uv run --locked python sections/03-collections-control-flow/assignments/016/tests/test_016.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/016/solution/task.py) and [walkthrough](assignments/016/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
