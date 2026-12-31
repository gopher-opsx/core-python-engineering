# 054 | System Commands and HTTP Integration

A helper prints tea, but the job that called it says it failed. Meanwhile the shop replies to a request for milk, and the application still can't show a price. In both cases we got an answer. How do we find out whether the operation succeeded?

## Two ways a useful-looking response can fail

```text
child Python -> stdout "tea"   stderr empty   returncode 2
                parent captures all three in result
```

The helper has already printed a word. We also have an exit code. Which one tells us whether the helper considered its work successful? We'll ask a similar question about the shop's reply.

### Check the prediction

```text
client.get -> MockTransport -> route -> response
/tea     200 -> raise_for_status passes -> stock 2
/milk    404 -> HTTPStatusError         -> milk 404
```

The child and client are separate examples. The HTTP requests come from the item loop. The local route supplies a body even for the 404. Checking status prevents using that body as valid stock.

**Try it independently.** Which library reply means a missing book and which must remain an error?

## Try the [prepared program](054-subprocess-and-http.py)

After lesson 053, use the current development tree. All commands here start at the student repository root in PowerShell or a POSIX shell. Run `uv sync --locked` once.

For the second lookup, did we fail to contact the shop or did the shop return a response we couldn't use?

```
uv run --locked python sections/09-standard-library/054-subprocess-and-http.py
```

```text
2 tea ''
tea 2
milk 404
```

Both the child and MockTransport run locally. No server is needed.

## Investigate

sections/09-standard-library/054-subprocess-and-http.py, line 26 in <module>, at `print(item, response.status_code)`. Inspect `item`. Expect 'milk'. Look at item in the handler. It's milk. We have a response and a status of four oh four. The prepared route supplies that response in memory. For tea the same client got a successful response and read a stock count of two. We check the status before reading the body because even the missing item has a body in this fixture.

Inspect existing values. Calling a method in a watch may repeat a write or consume an iterator.

## Beyond the example

Professional technique · Prefer a library call for work Python already supports. Pass trusted executable names and separate arguments to subprocess.run. A nonzero exit, TimeoutExpired, an HTTP status error and a transport error carry different evidence. Use a client context to close connections. Keep mock routes deterministic.

Compare the child exit code with the HTTP status code. Would zero mean success in both places?

### Further reading

A subprocess timeout limits waiting for the child. HTTPX has separate connection, read, write and pool timeouts. A timeout setting is not a total deadline for all work. A MockTransport handler returns a response directly.



## Independent practice

Build a book lookup that treats a missing book as normal. Think about what would go wrong if a server failure produced the same result.

Read the [requirements](assignments/054/README.md), edit the [starter](assignments/054/starter/task.py) and inspect the [checks](assignments/054/tests/test_054.py). Run `uv run --locked python sections/09-standard-library/assignments/054/tests/test_054.py`. Expect a failing check before your work and All checks passed afterwards. Then compare the [reference](assignments/054/solution/task.py) and [explanation](assignments/054/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
