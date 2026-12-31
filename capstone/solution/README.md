# Follow a batch

## What belongs inside the transaction?

```text
cli.run reads settings and calls read(source)
  core.summarize -> Sale validation -> units >= 2 -> casefold
  Tea 2 + tea 3 -> totals = {"tea": 5}
  milk 1 skipped     bad 0 -> warning for row 3
  storage.save in sales.db
     DELETE old totals -> INSERT new totals -> SELECT sorted rows
     normal exit commits | insert failure rolls back replacement
  cli.run writes report.json then report.csv -> returns saved
caller prints saved (059 driver also prints the source suffix)
```

The database and the two exports have separate failure boundaries. The driver reuses a temporary folder for all three passes. The installed command takes one source, a settings file and an output directory.

[cli](src/reporting_engine/cli.py) owns parsing and output. [core](src/reporting_engine/core.py) applies one row policy to all adapters. Filtering first prevents two tiny sales from qualifying together. [storage](src/reporting_engine/storage.py) commits a replacement snapshot only after all inserts succeed. Closing is separate from committing. The files are written after commit, so a file failure can leave the database ahead of the exports. Use trusted local fixtures and a dedicated output folder. The mock exercises response handling without testing network timing.

Run these commands from the student root on PowerShell, Linux or macOS. Building may download the uv_build backend. Use a fresh disposable output path.

    uv build capstone/solution --out-dir dist
    uv run --locked --with dist/academy_report-1.0.0-py3-none-any.whl academy-report capstone/sales.csv capstone/settings.toml dist/trial

Expect a warning for row 3 and tea with 5. Run the same command with sales.http to check replacement. The wheel supplies the application and the root lock supplies lesson dependencies. The distribution declares compatible ranges for downstream users.
