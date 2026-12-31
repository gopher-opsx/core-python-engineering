# 053 | Essential Standard Library Utilities

A help desk wants the busiest ticket queue and one example from queue a. One of the handwritten codes says bad. Counting every first letter would put that slip in the same queue as b1.

## The queue shrinks while groups grow

```text
popleft from queue      test whole code       append to
"a1"                    match                 groups["a"]
"bad"                   reject                -
"a2"                    match                 groups["a"]
"b1"                    match                 groups["b"]
```

If we grouped by the first letter straight away, the bad slip would count towards the second queue. What has to happen before it's safe to use that letter?

### Check the prediction

```text
groups["a"] = ["a1", "a2"] -> counts["a"] = 2
groups["b"] = ["b1"]       -> counts["b"] = 1
list(islice(groups["a"], 1)) -> sample = ["a1"]
```

The winning group is a. The sample explicitly selects a from the fixture. It does not compute which key won. The later date, identifier and digest examples are separate.

**Try it independently.** Which invalid repeat would slip through a prefix-only test?

## Try the [prepared program](053-standard-library-utilities.py)

After lesson 052, use the current development tree. All commands here start at the student repository root in PowerShell or a POSIX shell. Run `uv sync --locked` once.

If we ask for just the first example from a, will the second ticket still be available in the group?

```
uv run --locked python sections/09-standard-library/053-standard-library-utilities.py
```

```text
[('a', 2)] ['a1']
1970-01-01 5 32
```



## Investigate

sections/09-standard-library/053-standard-library-utilities.py, line 16 in <module>, at `print(counts.most_common(1), sample)`. Inspect `sample`. Expect ['a1']. The sample contains a1. The original group still contains a2 as well. We took a short slice from an iterator over a list. That's different from removing an entry from the queue. Don't try another removal in the watch window. That would change what the loop processes next.

Inspect existing values. Calling a method in a watch may repeat a write or consume an iterator.

## Beyond the example

Professional technique · deque supports removal from either end. Counter tracks frequencies. defaultdict creates a missing group on indexed access. islice advances the iterator it receives. UTC avoids a machine-local date. Use zoneinfo for named regions when time zone data is available. A version 5 UUID repeats for the same namespace and name. A digest describes bytes rather than a ticket's business identity.

Trace bad and b1. Which line prevents the first slip from adding to the count for b?

### Further reading

A named ZoneInfo region needs available time-zone data, which varies by machine. Use an aware UTC value for this portable fixture. A naive datetime omits that context. Use a real local zone only when the application requires local calendar rules.



## Independent practice

Design a duplicate detector for longer codes. Decide where validation belongs so two identical typing mistakes never appear as a repeat ticket.

Read the [requirements](assignments/053/README.md), edit the [starter](assignments/053/starter/task.py) and inspect the [checks](assignments/053/tests/test_053.py). Run `uv run --locked python sections/09-standard-library/assignments/053/tests/test_053.py`. Expect a failing check before your work and All checks passed afterwards. Then compare the [reference](assignments/053/solution/task.py) and [explanation](assignments/053/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
