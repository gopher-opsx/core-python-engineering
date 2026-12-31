# 059 | Capstone Application Implementation

Three stalls send us sales in three formats. If we use one report to plan tomorrow's stock, it shouldn't matter which stall sent a spreadsheet and which one sent a web response. Let's follow the same four sales all the way through.

## Who calls whom in the reporting engine?

```text
059 driver: demonstrate()       installed command: main()
             \                    /
              cli.run(source, config, out)
               |-- settings.toml -> minimum = 2
               |-- read(source) -> CSV / JSON / local HTTP rows
               |-- summarize(rows, minimum) -> totals
               |-- save(out / "sales.db", totals) -> saved
               |-- write report.json and report.csv from saved
               +-- return saved to the caller for printing
```

One route begins in our prepared demonstration. The other begins when someone types the installed command. They meet here. The controller asks for a total before it talks to the database. Where could we stop to check that number before anything is saved?

### Check the prediction

```text
core.summarize returns totals to cli.run BEFORE save
Tea 2 -> tea +2     tea 3 -> tea +3
milk 1 -> below 2   bad 0 -> rejected row 3
totals = {'tea': 5}  -> save replaces snapshot -> {'tea': 5}
driver output
csv {'tea': 5}
json {'tea': 5}
http {'tea': 5}
```

The two entry points are alternatives. The driver runs three fixtures in one temporary folder. The installed command processes one source per invocation. The database transaction does not include the two file writes. The chart omits temporary directory creation and error handlers.

**Try it independently.** Should a missing product compare equal to a product with zero sales?

## Try the [prepared program](059-capstone-implementation.py)

After lesson 058, use the current development tree. All commands here start at the student repository root in PowerShell or a POSIX shell. Run `uv sync --locked` once.

Will the two tea rows become one total before we write to SQLite, or does the database do the grouping?

```
uv run --locked python sections/10-professional-python/059-capstone-implementation.py
```

```text
csv {'tea': 5}
json {'tea': 5}
http {'tea': 5}
```

Open capstone/solution/src/reporting_engine/cli.py at run, core.py at summarize and storage.py at save. Expect three rejected-row warnings on stderr. Their position relative to stdout may vary.

## Investigate

Set the breakpoint in [the controller](../../capstone/solution/src/reporting_engine/cli.py), then activate [the driver](059-capstone-implementation.py) before F5. Follow the [core](../../capstone/solution/src/reporting_engine/core.py) and [repository](../../capstone/solution/src/reporting_engine/storage.py) separately.


capstone/solution/src/reporting_engine/cli.py, line 46 in run, at `saved = save(out / "sales.db", totals)`. Inspect `totals`. Expect {'tea': 5}. Look at totals just before save. We already have one key and five units. We validated each sale, folded the spelling to a common case and added two and three. The one milk sale was valid but below the threshold. The zero quantity failed validation. Only one of those exclusions produces a warning.

Inspect existing values. Calling a method in a watch may repeat a write or consume an iterator.

## Beyond the example

Professional technique · Trace demonstrate to cli.run, core.summarize and storage.save. The repeated folder tests replacement. A database transaction cannot roll back a separate JSON write. Plan recovery if you need both files to appear together. A simple in-memory report is enough when you never need to reopen it.

Compare a minimum of two with a minimum of three. Which sale disappears before aggregation and what total remains?

### Further reading

Use a dedicated output directory. Never point this exercise at an existing application database. The SQL transaction protects the replacement step only. CSV output is data for a parser and is not sanitized for spreadsheet formula execution.



## Independent practice

Reconcile two reports independently. A missing item and an item with a recorded zero have different meanings. How will you keep that distinction?

Read the [requirements](assignments/059/README.md), edit the [starter](assignments/059/starter/task.py) and inspect the [checks](assignments/059/tests/test_059.py). Run `uv run --locked python sections/10-professional-python/assignments/059/tests/test_059.py`. Expect a failing check before your work and All checks passed afterwards. Then compare the [reference](assignments/059/solution/task.py) and [explanation](assignments/059/solution/README.md).

[Section project](../../capstone/README.md) · [Course index](../../README.md)
