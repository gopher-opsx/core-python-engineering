# Preserve order while building a result

## Section 03 · A repeated product and an absent product

```text
013 ordered rows -> 014 (name, units) -> 015 totals by name
                                              |
016 expected names minus seen names <---------+
017 choose a rule -> 018 visit rows -> 019 select results
```

The project will distinguish an empty shelf from an unrecorded product. We'll begin with an ordered list that contains the same title twice.

## One removal changes every later position

```text
arrivals                 [Dune, Emma, Dune]
pending after copy, append and extend
index       0     1     2     3     4     5
pending   Dune  Emma  Dune  Jazz  Emma  Home
```

The position tells us which copy is coming off the cart. Cover the first title with your finger. Which book will move into position zero? What will the first two places contain?

### Check the prediction

```text
checked = pending.pop(0) -> Dune
index       0     1     2     3     4
pending   Emma  Dune  Jazz  Emma  Home
first_pair [Emma, Dune]    arrivals unchanged
```

Book names stand for strings. pop returns the removed element and changes pending. The slice reads the new front without removing another book.

**Try it independently.** Why should identical bin shortages stay separate?

## Essential
Predict which book moves to the front in [the returns example](focus/returns.py). Break at pending.pop(0) and step once. Check both the returned book and the shortened list. An index outside the list raises IndexError. A slice like items[:2] simply returns the available items.

## Pattern for the inventory task
Use this scaffold for visiting a list. You can reuse the loop structure before the dedicated lesson on loops.

```python
readings = [2, 8, 8, 3]
high = []
for reading in readings:
    if reading > 5:
        high.append(reading)
print(high)  # [8, 8]
```

The for line gives each value a turn. The indented if decides whether to keep it. The deeper indentation marks the action. Put the final return at the same indentation as for inside the supplied function. Returning inside the loop stops too early. Build a fresh list rather than deleting items as you visit them.

## Optional
Compare sorted(readings) with readings.sort() in a personal copy. Which expression gives you a new list? Which returns None? Explore the [longer examples](013-lists.py) for nested rows and stack operations.

Try [inventory shortages](assignments/013/README.md).

Run from the repository root with `uv run --locked python sections/03-collections-control-flow/focus/returns.py`.

## Practice route

From the student root run `uv run --locked python sections/03-collections-control-flow/focus/returns.py`. Read the [brief](assignments/013/README.md), edit the [starter](assignments/013/starter/task.py) and run `uv run --locked python sections/03-collections-control-flow/assignments/013/tests/test_restock.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/013/solution/task.py) and [walkthrough](assignments/013/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
