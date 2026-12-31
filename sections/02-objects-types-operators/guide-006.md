# Which edits should travel?

## Section 02 · How values become a bill

```text
006 names -> 007 numbers -> 008 text from a customer
                                  |
009 absent or zero? -> 010 which charges apply?
011 copy the right state    012 encode text for exchange
```

In the project you'll convert hours and charge only for time beyond an allowance. First let's see why two screens can show the same list.

## An edit travels through a shared list

```text
before append
queue  ----+--> list A ["Rain"]
remote ----+
saved  -------> list B ["Rain"]
```

Two arrows land on the same list. The third reaches a different list with the same song. If a friend adds a song through the remote, which screen should change with it?

### Check the prediction

```text
remote.append("Wind")
queue and remote --> A ["Rain", "Wind"]   saved --> B ["Rain"]

remote = ["Sun"]
queue  --> A ["Rain", "Wind"]   remote --> C ["Sun"]
saved  --> B ["Rain"]
```

A, B and C label distinct list objects. Appending changes A. Assigning a new list redirects only remote. Confirm both identity comparisons before stepping.

**Try it independently.** Which cart name needs a live reference and which needs a separate list?

## Essential
Open [the playlist](focus/playlist.py). Before running, draw one arrow per name. Break at remote.append and compare queue is remote before the addition and after the reassignment. Equality checks contents. Identity checks whether two names lead to one object.

```python
draft = ["title"]
review = draft
draft = ["new title"]
print(review)  # ['title']
```

Assigning a fresh list changes the binding of draft. To update every shared view, you would have to change the original object. To keep an earlier version, decide exactly when to take your copy.

## Optional
Try copying a list of lists and changing a nested item. A shallow copy keeps references to the same inner lists. Avoid using id numbers as saved identifiers.

Try [the checkout assignment](assignments/006/README.md), then revisit [the full examples](006-variables-and-references.py) for swapping names and type annotations.

Run from the repository root with `uv run --locked python sections/02-objects-types-operators/focus/playlist.py`.

## Practice route

From the student root run `uv run --locked python sections/02-objects-types-operators/focus/playlist.py`. Read the [brief](assignments/006/README.md), edit the [starter](assignments/006/starter/task.py) and run `uv run --locked python sections/02-objects-types-operators/assignments/006/tests/test_cart.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/006/solution/task.py) and [walkthrough](assignments/006/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
