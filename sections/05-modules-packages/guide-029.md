# 029 | Dependencies and Reproducible Environments

## Where the two version strings come from

```text
uv.lock                                  project environment
lock["package"]                          installed metadata
first row named "pytest"                 version("pytest")
         |                                       |
       pinned                                  actual
```

One side describes a version that was selected for us. The other describes what this interpreter can actually find. Reading the same file twice wouldn't tell us whether those two things agree.

### Check the prediction

```text
               actual == pinned -> Match: True
```

The chart omits the changing version numbers. Inspect the two strings in this locked installation. The comparison checks only pytest.

**Try it independently.** How can an installed extra be harmless when checking missing tools?

## Essential skill

Project requirements describe acceptable versions. The lock records a resolution. Package metadata shows which distribution is visible to the running interpreter.

[Open the example](029-dependency-management.py). Use the current development root and run `uv run --locked python sections/05-modules-packages/029-dependency-management.py`. Predict what changes before you press Enter.

### Investigation

Does reading uv.lock establish installation?

In VS Code stop at `print("Match:", actual == pinned)` in module. Watch `actual == pinned`. Compare the first hit with `True`. No. The example obtains the installed version separately and compares the values.

## Optional depth

Development groups support local work. An optional extra exposes an installable feature. A lock can include different platform branches. This lookup assumes the single pytest record in this project.

Experiment in a personal copy: Compare the Python pin with the supported range and identify which requirement could admit another patch release.

[Independent assignment](assignments/029/README.md) | [Primary reference](https://docs.python.org/3.14/tutorial/venv.html)

## Practice route

From the student root run `uv run --locked python sections/05-modules-packages/029-dependency-management.py`. Read the [brief](assignments/029/README.md), edit the [starter](assignments/029/starter/task.py) and run `uv run --locked python sections/05-modules-packages/assignments/029/tests/test_029.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/029/solution/task.py) and [walkthrough](assignments/029/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
