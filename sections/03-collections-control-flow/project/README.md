# Inventory Analysis and Reporting System

## Inventory has two kinds of shortage

```text
rows           (tea, 2)   (rice, 0)   (tea, 3)
expected       tea         rice        oil
minimum        5
outputs        totals      low         missing
```

Use the supplied inputs in solve. Combine repeat entries, identify low stock and compare the recorded names with the expected set.

A warehouse receives several deliveries for the same item. Consolidate them and flag products that need attention. Practise choosing a collection for each part of a report.

## Before you start

The function shell, sample driver and return annotation are supplied. Use `return totals, low, missing` inside the shell once you have calculated those three values. Use a loop, unpacking, dictionary lookup, set operations, a condition and a comprehension. Open [the starter](starter/task.py). The function shell, imports, annotations and sample call are supplied wherever needed. Replace the TODO region, including any placeholder exception. You can use the prepared tests without learning their implementation.

## Requirements and acceptance

Given a list of product and quantity pairs, an expected set and a nonnegative minimum, sum all nonnegative quantities by name. Report sorted observed names below the minimum and sorted expected names never observed. Zero stock is observed. Include unplanned items in totals. Do not mutate inputs.

### Sample data and expected result

Rows [("tea",2),("rice",0),("tea",3)], expected {"tea","rice","oil"}, minimum 5 produce ({"tea":5,"rice":0}, ["rice"], ["oil"]).

Run your saved program with `uv run --locked python starter/task.py` from the project folder to see the sample report. The driver and example data are supplied.

## Verify

Open a terminal in `sections/03-collections-control-flow/project` relative to the development root. Run `uv run --locked python tests/test_project.py`. This runs the supplied checks against your saved starter. A placeholder error is expected initially. If a check fails, read the last error and the input on the assertion line. Pause in solve with that input and find the first unexpected value. Save and repeat until you see `All checks passed`. Also check your approach against the requirements.

## Debugging hint

Pause before building the low list. Inspect totals after the second tea delivery. Check whether a zero count is a missing key.

## After your attempt

Compare [the reference](solution/task.py) and [walkthrough](solution/README.md). Run `uv run --locked pytest -q tests/test_project.py` for the same checks on the reference. A passing reference is independent of your starter.

Optional extension: Produce a separate sorted report of unexpected items.
