# 060 | Packaging, Execution and Continuous Integration

The report runs in our editor. A colleague installs the package and types the advertised command. How do we know the command actually reaches the code we just reviewed?

## Finding a module and proving an installation

```text
capstone/solution/pyproject.toml
  academy-report -> reporting_engine.cli:main
  module   reporting_engine.cli -> src/reporting_engine/cli.py
  function main                 -> called by installed launcher
metadata check: target.is_file() -> True
```

We can point to a file on this computer. A colleague will start with an installed command. Which parts of that journey have we actually tested just by finding the file?

### Check the prediction

```text
each CI matrix job (Windows / Ubuntu)
checkout -> setup uv and Python -> locked sync -> pytest
  -> Ruff lint and format check -> reviewed Pyright baseline
  -> build sdist and wheel -> run with wheel -> academy-report
sample sales.csv -> warning for row 3 and {'tea': 5}
```

The first panel describes the small metadata demo. The lower panel describes the workflow definition. Local installation exercises the entry point. Hosted execution remains unverified.

**Try it independently.** What mistake could pass a check for a colon but still break a launcher?

## Try the [prepared program](060-packaging-and-ci.py)

After lesson 059, use the current development tree. All commands here start at the student repository root in PowerShell or a POSIX shell. Run `uv sync --locked` once.

If the file exists, have we proved that the installed command works?

```
uv run --locked python sections/10-professional-python/060-packaging-and-ci.py
```

```text
reporting_engine.cli:main True
```

From the student root run `uv build capstone/solution --out-dir dist` then `uv run --locked --with dist/academy_report-1.0.0-py3-none-any.whl academy-report capstone/sales.csv capstone/settings.toml dist/trial`. Use a disposable dist/trial. Expect a warning for row 3 and tea with 5. Compare capstone/solution/pyproject.toml and .github/workflows/verify.yml.

## Investigate

sections/10-professional-python/060-packaging-and-ci.py, line 9 in <module>, at `print(entry, target.is_file())`. Inspect `entry`. Expect 'reporting_engine.cli:main'. We've found the module on this machine. We could still have misspelled the function or left the module out of the distribution. That's why the next check builds the archive and the wheel. Look at the actual filename. We give that wheel to uv and ask for the command by name. We don't run the source file directly.

Inspect existing values. Calling a method in a watch may repeat a write or consume an iterator.

## Beyond the example

Professional technique · A source archive supports rebuilding. A wheel carries installable files and entry-point metadata. Keep package metadata separate from the development environment lock. For an internal script a direct Python invocation may suffice. Build a distribution when others need a repeatable installation.

Imagine replacing main with missing while leaving the module untouched. Which check could still pass?

### Further reading

The development lock covers the student environment. Build requirements are resolved separately. Hosted verification still needs an actual workflow run. Local installation does not publish a distribution.



## Independent practice

Inspect release metadata before a build. Decide what you can prove by parsing the target and which questions still require installing the wheel.

Read the [requirements](assignments/060/README.md), edit the [starter](assignments/060/starter/task.py) and inspect the [checks](assignments/060/tests/test_060.py). Run `uv run --locked python sections/10-professional-python/assignments/060/tests/test_060.py`. Expect a failing check before your work and All checks passed afterwards. Then compare the [reference](assignments/060/solution/task.py) and [explanation](assignments/060/solution/README.md).

[Section project](../../capstone/README.md) · [Course index](../../README.md)
