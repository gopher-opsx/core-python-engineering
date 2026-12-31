# Creating and Running Our First Python Project

## From occupied seats to a percentage

```text
occupied = 18        capacity = 24
    18 seats used out of 24 seats
    [######][######][######][......]
     used    used    used     free
```

Each group holds six seats. Three of the four groups are full. So we can predict the share before looking at the calculation. Which number describes the whole room?

### Check the prediction

```text
fraction = 18 / 24 = 0.75
percent  = 0.75 * 100 = 75.0
```

Inspect fraction and percent together. Scaling changes the unit of the answer while the occupied seats stay the same.

**Try it independently.** Where should yesterday's pages join today's count?

## Essential

From the project root, create a personal scratch folder and save a copy of this example as report.py. Check the extension, save and run uv run --locked python scratch/report.py. Run the original from its printed path for comparison.

Run [the short example](focus/capacity.py) from the repository root with `uv run --locked python sections/01-python-environment/focus/capacity.py`. Predict the result first. In VS Code break at `print("Seats used:", percent)` and inspect `percent` before stepping. If the value surprises you, trace its inputs back one statement.

## Optional deeper study

A percentage needs compatible units and a positive capacity. The extended example calculates CPU and memory independently and classifies thresholds. Test 75 and 90 before deciding whether a boundary belongs in the higher band.

Try this in a personal copy: Try 12 seats out of 16. Predict the percentage before starting.

[Full original demonstration](005-first-python-project.py) · [Independent task](assignments/005/README.md) · [Python 3.14 reference](https://docs.python.org/3.14/tutorial/interpreter.html)

## Practice route

From the student root run `uv run --locked python sections/01-python-environment/focus/capacity.py`. Read the [brief](assignments/005/README.md), edit the [starter](assignments/005/starter/task.py) and run `uv run --locked python sections/01-python-environment/assignments/005/tests/test_005.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/005/solution/task.py) and [walkthrough](assignments/005/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
