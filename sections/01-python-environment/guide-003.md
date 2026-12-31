# Installing Python and Configuring VS Code

## Which Python started this process?

```text
VS Code interpreter selection (debug run)
            |
            v
running Python
   sys.prefix       -> current environment
   sys.base_prefix  -> base installation
```

Both prefixes describe one running program. One tells us where this environment lives. The other points back to the installation it came from. Two terminals could show the same version and still use different environments.

### Check the prediction

```text
different prefixes -> isolated = True
sys.version.split()[0] -> "3.14.7"
```

The terminal command uses uv to select the project environment independently of the editor. In the course virtual environment the prefixes differ. That test alone cannot identify which virtual environment was selected.

**Try it independently.** Can a different virtual environment still pass the isolation check?

## Essential

Install Python 3.14.7 and VS Code with Python and Python Debugger. Open the repository folder. After uv sync --locked choose Python: Select Interpreter and select .venv/Scripts/python.exe on Windows or .venv/bin/python elsewhere. Use a fresh terminal.

Run [the short example](focus/interpreter.py) from the repository root with `uv run --locked python sections/01-python-environment/focus/interpreter.py`. Predict the result first. In VS Code break at `print("Project environment:", isolated)` and inspect `isolated` before stepping. If the value surprises you, trace its inputs back one statement.

## Optional deeper study

sys.executable identifies the process that actually started. Different prefixes indicate a virtual environment. This alone cannot identify which project owns it. Compare the executable path with the intended folder.

Try this in a personal copy: Compare the executable in the debugger with the one from uv run --locked python -c "import sys; print(sys.executable)".

[Full original demonstration](003-python-and-vscode-setup.py) · [Independent task](assignments/003/README.md) · [Python 3.14 reference](https://docs.python.org/3.14/library/sys.html)

## Practice route

From the student root run `uv run --locked python sections/01-python-environment/focus/interpreter.py`. Read the [brief](assignments/003/README.md), edit the [starter](assignments/003/starter/task.py) and run `uv run --locked python sections/01-python-environment/assignments/003/tests/test_003.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/003/solution/task.py) and [walkthrough](assignments/003/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
