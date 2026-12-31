# 052 | Data Formats and Application Configuration

A list has three items. Our settings say to show two, but one computer only shows tea. Before we blame the file reader, let's count how many rows made it into memory.

## Three rows and two possible limits

```text
CSV header item -> rows: tea, milk, bread
defaults["limit"] = 2       env["LIMIT"] = "1"
            \               /
           select(env) chooses override if present
```

The reader has already done its job. All three items are in memory. If the screen shows only one, where should we look before changing the file reader?

### Check the prediction

```text
int("1") -> limit = 1 -> rows[:1] -> [{"item": "tea"}]
select({}) -> 2         rows still contains three dictionaries
```

The temporary override wins for the first call. The empty mapping uses the default. The top row abbreviates each dictionary to its item value.

**Try it independently.** Does an explicitly blank export setting mean the same thing as a missing setting?

## Try the [prepared program](052-data-and-configuration.py)

After lesson 051, use the current development tree. All commands here start at the student repository root in PowerShell or a POSIX shell. Run `uv sync --locked` once.

Which value reaches the slice when both sources have a limit?

```
uv run --locked python sections/09-standard-library/052-data-and-configuration.py
```

```text
[{"item": "tea"}] 2
```



## Investigate

sections/09-standard-library/052-data-and-configuration.py, line 20 in <module>, at `print(json.dumps(rows[:limit]), select({}))`. Inspect `limit`. Expect 1. We still have three rows. The selected limit is one. Environment values arrive as strings, so the conversion happens before the comparison and the slice. A zero or negative value is rejected. Without that check, a negative slice could quietly drop the last few items and look reasonable.

Inspect existing values. Calling a method in a watch may repeat a write or consume an iterator.

## Beyond the example

Essential · Parse the format, resolve precedence and validate the selected value in separate steps. json.loads reads JSON text. tomllib.loads reads TOML text. The standard csv reader handles quoted commas. Adding another format introduces a dependency and a second set of parsing rules.

Compare a missing LIMIT, a text zero and a text one. Identify which case should fail before any output is serialized.

### Further reading

The prepared patch restores the original setting to make LIMIT deterministic. Do not expand or record the environment mapping because unrelated variables can contain private data. Inspect only limit and rows.



## Independent practice

Choose an export format. Work out what to do when someone explicitly supplies a blank override even though the file contains a valid setting.

Read the [requirements](assignments/052/README.md), edit the [starter](assignments/052/starter/task.py) and inspect the [checks](assignments/052/tests/test_052.py). Run `uv run --locked python sections/09-standard-library/assignments/052/tests/test_052.py`. Expect a failing check before your work and All checks passed afterwards. Then compare the [reference](assignments/052/solution/task.py) and [explanation](assignments/052/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
