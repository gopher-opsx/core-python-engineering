# Quiet on import | Solution walkthrough

The guard separates building the module namespace from running a command. Returning zero lets the caller choose how to end the process.

Trace the example by hand before trying a different case.

From the student root run `uv run --locked python sections/05-modules-packages/assignments/028/solution/task.py` after implementation. Expect Welcome and exit code zero.
