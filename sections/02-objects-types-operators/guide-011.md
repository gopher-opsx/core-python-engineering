# Mutable and Immutable Objects

## Copying the shelf or copying the contents

```text
outer lists                  inner lists
original --> A --[0]--+----> X ["tea"]
draft    --> B --[0]--+
snapshot --> C --[0]-------> Y ["tea"]
```

We already have three different outer lists. The surprising part is one level down. Two slots still point to the same inner list. Which list will actually receive the milk?

### Check the prediction

```text
draft[0].append("milk") changes X
original[0] and draft[0] --> X ["tea", "milk"]
snapshot[0]              --> Y ["tea"]
```

The labels distinguish objects, not variable names in the program. Check inner identity before the edit. A deep copy separates the inner list in this example.

**Try it independently.** How far down must the copy reach to protect a training plan?

## Essential

A shallow copy duplicates only the outer list. Compare the identity of the inner lists separately. Changing a nested row can affect the source even when the two outer objects are different.

Run [the short example](focus/drafts.py) from the repository root with `uv run --locked python sections/02-objects-types-operators/focus/drafts.py`. Predict the result first. In VS Code break at `print("Original:", original)` and inspect `draft[0] is original[0]` before stepping. If the value surprises you, trace its inputs back one statement.

The demonstration uses `from copy import deepcopy` at the top of the file and `snapshot = deepcopy(original)` before making the change.

## Optional deeper study

deepcopy tracks objects already copied. Repeated references inside one structure can stay shared in the copy. It can be cheaper to copy just the part that changes.

Try this in a personal copy: Append a new row to the outer draft. Compare that effect with adding a title inside its first row.

[Full original demonstration](011-mutability-and-copying.py) · [Independent task](assignments/011/README.md) · [Python 3.14 reference](https://docs.python.org/3.14/library/copy.html)

## Practice route

From the student root run `uv run --locked python sections/02-objects-types-operators/focus/drafts.py`. Read the [brief](assignments/011/README.md), edit the [starter](assignments/011/starter/task.py) and run `uv run --locked python sections/02-objects-types-operators/assignments/011/tests/test_011.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/011/solution/task.py) and [walkthrough](assignments/011/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
