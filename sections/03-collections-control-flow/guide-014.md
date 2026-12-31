# Tuples and Sequence Unpacking

## Fix the ends and collect the middle

```text
route    ("York", "Leeds", "Derby", "Bath")
             |    \______________/     |
           start       *stops         end
```

We know what the two ends mean. The number of stations between them can change. Reserve the ends first. Which values still need a home?

### Check the prediction

```text
start = "York"   stops = ["Leeds", "Derby"]   end = "Bath"
route remains the original tuple
```

The starred target receives a list even though the input is a tuple. With only two stations, that list would be empty.

**Try it independently.** Predict the middle list for a relay with only two entries.

## Essential

In first, *middle, last = route the endpoints each consume one value. Python collects the rest in a list, even if route is a tuple. An empty middle is valid.

Run [the short example](focus/journey.py) from the repository root with `uv run --locked python sections/03-collections-control-flow/focus/journey.py`. Predict the result first. In VS Code break at `print("Stops:", stops)` and inspect `stops` before stepping. If the value surprises you, trace its inputs back one statement.

## Optional deeper study

A single item tuple requires a trailing comma. Ordinary unpacking requires exact arity. With two items and one target, expect ValueError. The Python 3.14.7 example mentions expected 1, got 2. Wording can vary.

Try this in a personal copy: Try a direct trip with two stations, then a one-station route. Predict which binding fails.

[Full original demonstration](014-tuples-and-unpacking.py) · [Independent task](assignments/014/README.md) · [Python 3.14 reference](https://docs.python.org/3.14/tutorial/datastructures.html)

## Practice route

From the student root run `uv run --locked python sections/03-collections-control-flow/focus/journey.py`. Read the [brief](assignments/014/README.md), edit the [starter](assignments/014/starter/task.py) and run `uv run --locked python sections/03-collections-control-flow/assignments/014/tests/test_014.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/014/solution/task.py) and [walkthrough](assignments/014/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
