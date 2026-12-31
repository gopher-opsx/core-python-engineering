# 058 | Logging and Production Coding Practices

A customer pastes a private note into the quantity box. Support needs to find the broken row. How much of that note should end up in the application log?

## What leaves the validation boundary?

```text
row    raw         conversion      rule
 0     "2"         2               positive
 1     "private"   ValueError      skipped
 2     "0"         0               nonpositive
```

One input can't be read as a number. Another is a number we can't accept. We want enough information to find both rows. Which pieces should cross into the log?

### Check the prediction

```text
row    log output                           accept returns
 0     INFO row=0 accepted                       True
 1     WARNING row=1 invalid units               False
 2     WARNING row=2 nonpositive units           False
sum of returned flags -> 1
```

Only the row index and a reason are logged. The return value drives the count independently of the configured logging level.

**Try it independently.** Which identifying detail could help support without exposing an address?

## Try the [prepared program](058-logging-and-reliability.py)

After lesson 057, use the current development tree. All commands here start at the student repository root in PowerShell or a POSIX shell. Run `uv sync --locked` once.

Which row reaches the conversion warning, and does a quantity of zero take the same path?

```
uv run --locked python sections/10-professional-python/058-logging-and-reliability.py
```

```text
INFO row=0 accepted
WARNING row=1 invalid units
WARNING row=2 nonpositive units
1
```



## Investigate

sections/10-professional-python/058-logging-and-reliability.py, line 11 in accept, at `logger.warning("row=%d invalid units", row)`. Inspect `row`. Expect 1. At the first warning we're on row one, counting from zero. The original text is visible locally in the debugger. Keep that pane off the recording if you're ever using real data. The message only needs an index and a reason. Zero converts successfully, so we reach a different warning on row two.

Inspect existing values. Calling a method in a watch may repeat a write or consume an iterator.

## Beyond the example

Professional technique · Configure handlers at the application entry point. Use INFO for routine context and WARNING for a recoverable issue. Unexpected failures may need exception logging in a protected destination. Review exception text first because it can contain the original input. Keep timeouts and cleanup in the operations that own resources.

Sketch the output at WARNING level. Which line should disappear and which result should remain?

### Further reading

Do not assume logs and ordinary output share a destination. This prepared script explicitly routes logging to stdout. The reporting application uses the default warning stream. Avoid duplicate handlers in imported modules.



## Independent practice

Report malformed signups without logging an email address. Decide what evidence someone could safely use to find the row later.

Read the [requirements](assignments/058/README.md), edit the [starter](assignments/058/starter/task.py) and inspect the [checks](assignments/058/tests/test_058.py). Run `uv run --locked python sections/10-professional-python/assignments/058/tests/test_058.py`. Expect a failing check before your work and All checks passed afterwards. Then compare the [reference](assignments/058/solution/task.py) and [explanation](assignments/058/solution/README.md).

[Section project](../../capstone/README.md) · [Course index](../../README.md)
