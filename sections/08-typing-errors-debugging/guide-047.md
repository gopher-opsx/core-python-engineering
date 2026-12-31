# 047 | Runtime Data Validation with Pydantic

An order looks fine on a form. The name has a little extra space, and the quantity is a two written as text. Should we send it to the kitchen or ask the customer to try again? That depends on what the form promised to send us.

## One order, two validation policies

```text
data = {"name": " Ada ", "line": {"units": "2"}}
             |                           |
Order.clean trims the name      Line expects int > 0
```

There are two decisions here. Should we tidy the name? Should we accept a number that arrived as text? The second decision happens inside the order line, so a useful error needs to tell us how to get there.

### Check the prediction

```text
default model_validate(data) -> model_dump()
{"name": "Ada", "line": {"units": 2}}

strict=True on original data -> ValidationError
error.errors()[0]["loc"]     -> ('line', 'units')
```

Both calls start from data. The first produces a model. The second requires a genuine integer and reports the nested location. The input dictionary remains unchanged.

**Try it independently.** Should a Boolean switch qualify as a retry count?

## Try the [prepared program](047-pydantic-validation.py)

After lesson 046, use the current development tree. All commands here start at the student repository root in PowerShell or a POSIX shell. Run `uv sync --locked` once.

Will the same dictionary pass both calls to model_validate?

```
uv run --locked python sections/08-typing-errors-debugging/047-pydantic-validation.py
```

```text
{'name': 'Ada', 'line': {'units': 2}}
('line', 'units')
```



## Investigate

sections/08-typing-errors-debugging/047-pydantic-validation.py, line 25 in <module>, at `print(error.errors()[0]["loc"])`. Inspect `data`. Expect {'name': ' Ada ', 'line': {'units': '2'}}. Look closely at the first output. Ada has lost the padding, and two has lost its quotes. The model accepted a conversion. The dump shows the values we'd pass on. Now look at data in the error handler. The original still has spaces and quotes. The second call started from that original and asked for strict checking. We get a path through line to units. That's a specific field we can point out to the person who supplied it.

Inspect existing values. Calling a method in a watch may repeat a write or consume an iterator.

## Beyond the example

Professional technique · Use Field(strict=True, ge=0, le=5) for an inclusive constrained integer. ConfigDict(extra="forbid") rejects unexpected fields. A field validator can return normalized data or raise ValueError. Pydantic collects validation failures. A plain conditional is sufficient for one simple internal check.

Compare a blank name with zero units. Which paths would you use to attach messages to the form?

### Further reading

model_dump returns Python data. model_dump_json produces JSON text. ValidationError.errors can include the original input. Project a safe set of fields for diagnostics, and handle an empty location for a model-level error.



## Independent practice

Choose the settings a retry loop can safely accept. In particular, decide whether a switch set to true should count as one retry.

Read the [requirements](assignments/047/README.md), edit the [starter](assignments/047/starter/task.py) and inspect the [checks](assignments/047/tests/test_047.py). Run `uv run --locked python sections/08-typing-errors-debugging/assignments/047/tests/test_047.py`. Expect a failing check before your work and All checks passed afterwards. Then compare the [reference](assignments/047/solution/task.py) and [explanation](assignments/047/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
