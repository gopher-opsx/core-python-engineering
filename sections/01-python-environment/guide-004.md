# Modern Python Project Management with uv

## Declared requirements and installed tools

```text
pyproject.toml
+-- project.dependencies     []
+-- dependency-groups
    +-- dev       pyright, pytest, ruff
    +-- lessons   pydantic, httpx
```

The empty brackets answer a very narrow question. Now move down to the group called dev. That's a different place to look for the testing tools. Which part can our small reader check without installing anything?

### Check the prediction

```text
uv.lock + project settings --uv sync --locked--> .venv
project_state.py reads pyproject.toml
   has_dev = True      Runtime dependencies: []
```

The script reads declarations. The sync arrow describes setup performed before the script runs. A declared group alone cannot prove an installation succeeded.

**Try it independently.** Choose versions where both tools agree but miss the required pin.

## Essential

With uv installed, run uv python install 3.14.7 then uv sync --locked at the project root. Check uv run --locked python --version. The lock records a resolved set. The project file states requirements. The environment contains installed packages.

Run [the short example](focus/project_state.py) from the repository root with `uv run --locked python sections/01-python-environment/focus/project_state.py`. Predict the result first. In VS Code break at `print("Development group:", has_dev)` and inspect `has_dev` before stepping. If the value surprises you, trace its inputs back one statement.

An exact version comparison uses two equals signs. For example, `"3.14.7" == "3.14.6"` returns False. A single equals sign assigns a value instead.

## Optional deeper study

The prepared reader uses tomllib to inspect the development declaration. A group can exist without being installed. See the full example for package records and compare the historical tag before assuming counts are fixed.

Try this in a personal copy: Identify the version pin and locate the three direct development entries without editing them.

[Full original demonstration](004-modern-python-with-uv.py) · [Independent task](assignments/004/README.md) · [Python 3.14 reference](https://docs.python.org/3.14/tutorial/venv.html)

## Practice route

From the student root run `uv run --locked python sections/01-python-environment/focus/project_state.py`. Read the [brief](assignments/004/README.md), edit the [starter](assignments/004/starter/task.py) and run `uv run --locked python sections/01-python-environment/assignments/004/tests/test_004.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/004/solution/task.py) and [walkthrough](assignments/004/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)


The root project is a teaching workspace. Its default groups install development tools and the two lesson libraries. Inspect dependency-groups.lessons in pyproject.toml. The capstone distribution has its own runtime list. Check the selected interpreter before diagnosing a missing import.
