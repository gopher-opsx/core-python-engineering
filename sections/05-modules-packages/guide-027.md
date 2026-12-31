# 027 | Packages and Application Structure

## How label reaches the caller

```text
027-packages.py       from parcel_shop import label
parcel_shop/
+-- __init__.py       from .labels import label
+-- labels.py         from .settings import PREFIX
+-- settings.py       PREFIX = "BOX"
```

The caller sees a short name at the package entrance. The work happens in a different file. Follow the imports until we find the letters that will go in front of parcel seven.

### Check the prediction

```text
settings.PREFIX -> labels.label -> package name label
label(7) -> "BOX-007" -> printed -> Manifest: BOX-007
```

The tree shows file ownership. The lower arrows show how definitions become available. Padding to three digits happens inside label.

**Try it independently.** Which name must be available directly from the festival package?

## Essential skill

A regular package has an initializer. It can offer a small public interface even when the actual work crosses several sibling modules.

[Open the example](027-packages.py). Use the current development root and run `uv run --locked python sections/05-modules-packages/027-packages.py`. Predict what changes before you press Enter.

### Investigation

Why would opening labels.py directly give a relative import error?

In VS Code stop at `print("Manifest:", printed)` in module. Watch `printed`. Compare the first hit with `'BOX-007'`. A relative import needs package context. Start with the supplied entry file so the package has its proper name.

## Optional depth

A namespace package can span locations without a conventional initializer. __all__ influences wildcard imports. It cannot prevent direct access to an internal name.

Experiment in a personal copy: Move the prefix to another module in a scratch copy and keep the caller unchanged.

[Independent assignment](assignments/027/README.md) | [Primary reference](https://docs.python.org/3.14/reference/import.html)

## Practice route

From the student root run `uv run --locked python sections/05-modules-packages/027-packages.py`. Read the [brief](assignments/027/README.md), edit the [starter](assignments/027/starter/task.py) and run `uv run --locked python sections/05-modules-packages/assignments/027/tests/test_027.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/027/solution/task.py) and [walkthrough](assignments/027/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
