# Modular Command-Line Application | Solution walkthrough

## Success and failure at the command boundary

```text
task.py -> solve("8") -> pages = 8 -> price(8, 5) -> 40
                                  <- "Print 40 cents"
"bad" -> int fails -----+
"-1"  -> negative ------+-> ValueError -> Invalid pages, exit 2
```

The driver prints the successful string. The other two rows describe separate command invocations exercised by the checks.

The entry point handles arguments and predictable user mistakes. The adapter converts a string exactly once. The pricing rule only needs integers and has no dependence on the command line.

Trace the example by hand before trying a different case.

From the student root run `uv run --locked python sections/05-modules-packages/project/solution/task.py 8` after implementation. Expect Print 40 cents. solve("4",7) returns Print 28 cents.
