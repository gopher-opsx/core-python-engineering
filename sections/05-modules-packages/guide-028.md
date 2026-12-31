# 028 | Python Application Entry Points

## Defining main and choosing when to run it

```text
load definitions -> main is available
__name__ == "__main__" ?
    no  -> imported definitions, no dispatch message
    yes -> call main()
```

Both routes create the function. Only one route calls it automatically. If a second program just wants to use that function later, which route should it take?

### Check the prediction

```text
main: message = "Ready for dispatch"
      print(message) -> return 0 -> SystemExit(0)
```

The recording runs the direct branch. The import branch is a comparison. The message goes to the terminal while the status goes to the launching process.

**Try it independently.** Which statement would accidentally print a greeting during import?

## Essential skill

A file launched as the top-level program runs under __main__. An ordinary import usually gives it its qualified module name. A guard selects the startup path.

[Open the example](028-application-entry-points.py). Use the current development root and run `uv run --locked python sections/05-modules-packages/028-application-entry-points.py`. Predict what changes before you press Enter.

### Investigation

Why does the command print once but loading the definitions prints nothing?

In VS Code stop at `return 0` in main. Watch `message`. Compare the first hit with `'Ready for dispatch'`. The guard controls the call. Defining main alone does not run its body.

## Optional depth

A console entry point installed from package metadata can invoke main directly. Returning an integer allows tests to examine status without exiting. SystemExit is outside the Exception hierarchy.

Experiment in a personal copy: Load the file with runpy.run_path and compare its name with direct execution.

[Independent assignment](assignments/028/README.md) | [Primary reference](https://docs.python.org/3.14/library/__main__.html)

## Practice route

From the student root run `uv run --locked python sections/05-modules-packages/028-application-entry-points.py`. Read the [brief](assignments/028/README.md), edit the [starter](assignments/028/starter/task.py) and run `uv run --locked python sections/05-modules-packages/assignments/028/tests/test_028.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/028/solution/task.py) and [walkthrough](assignments/028/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
