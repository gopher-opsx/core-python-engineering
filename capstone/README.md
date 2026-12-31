# Python Data Processing and Reporting Engine

## One batch, three interchangeable sources

```text
sales.csv   sales.json   sales.http (local fixture)
    \           |           /
      read ONE source per invocation
settings.toml -> minimum = 2
rows: Tea 2     tea 3     milk 1     bad 0
goal: one snapshot -> terminal, report.json, report.csv
```

The supplied CLI, adapters, Sale model and writers surround your work. Implement summarize and save in the starter package. Repeating a run must replace the snapshot.

A stall receives the same sales in three formats. Turn each batch into one reproducible restocking report. Work from the student repository root in PowerShell or a POSIX shell. Sync with **uv sync --locked**. Use a new output folder for each retained report. A repeat run replaces the totals table and both report files.

## Independent build

1. Read [the controller](starter/src/reporting_engine/cli.py), [settings](settings.toml) and [sample](sales.csv). CSV needs exactly two headers, item and units, in either order. Invalid or duplicate headers fail the command before the existing database is touched. The CLI, adapters, model, output writers and build metadata are supplied. The .http file is a local JSON response for HTTPX MockTransport. No server or account is involved.
2. Implement summarize in [core](starter/src/reporting_engine/core.py). Validate each row using Sale.model_validate. Log only the zero-based index of each invalid row at warning level as “Rejected row 3” for the fourth row. Continue with valid rows. Apply minimum **per row**, include equality, casefold trimmed names, sum units and return a dictionary sorted by name. Choose how to separate parsing and aggregation. The supplied validator accepts integers and ASCII decimal strings for CSV compatibility. It rejects switches, fractions and nonpositive counts.
3. Implement save in [storage](starter/src/reporting_engine/storage.py). Create totals(item TEXT PRIMARY KEY, units INTEGER) if needed. Replace its contents atomically with parameterized inserts. Read back a sorted mapping and close the connection even on errors. Decide where the transaction begins. Empty input clears old rows.
4. Add a regression test of your own. Compare [JSON](sales.json), [CSV](sales.csv) and [mock HTTP](sales.http). Tea 2 and tea 3 combine to 5. Milk falls below 2. Row 3 is invalid. Expect only tea with 5 on stdout, in SQLite and both exports. Bad configuration and non-array JSON exit 1. Empty arrays yield {}.

## Check your work

From the student root run **uv run --locked python capstone/tests/test_report.py**. Expect a failure until both TODOs work, then All checks passed. Optional hint: use Counter and a closing context around the transaction. Break at save in the controller. Did filtering happen before aggregation? Inspect totals without rerunning database operations. For direct execution use **uv run --locked python capstone/try_report.py** from the student root for a temporary run.

After your attempt read the [design review](solution/README.md) and run **uv run --locked pytest -q capstone/tests** from the student root. [Lesson 059](../sections/10-professional-python/guide-059.md) follows execution. [Lesson 060](../sections/10-professional-python/guide-060.md) checks distribution.
