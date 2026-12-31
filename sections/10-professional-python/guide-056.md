# 056 | Automated Testing with pytest

## Section 10 · How do we know the application works?

```text
056 test a rule -> 057 inspect code -> 058 explain failures
                         |
059 run one batch through the reporting engine
                         |
060 install the wheel -> run the command from CI
```

The capstone combines those skills. We'll begin with a receipt whose expected price depends on the test setup.

A receipt says six on my machine and four on yours. The quantity is two in both places. How can we turn that disagreement into a test that behaves the same way tomorrow?

## Separate the direct run from the test cases

```text
script: temporary PRICE="3" -> price(2) -> print 6
pytest: test_price gets a fresh receipt path for each case
             n    expected    text read back
             0       0             "0"
             2       6             "6"
```

We see the number six before the tests even start. In the table the same quantity appears again. This time we have to read a receipt and compare its contents with a known answer.

### Check the prediction

```text
test_negative -> price(-1) raises ValueError -> expected
normal run: 3 tests pass
separate receipt_failure.py: actual 6 != expected 4
```

The negative case succeeds because the exception is expected. The separate stale expectation is excluded from automatic discovery.

**Try it independently.** Which shipping test catches a single mistaken comparison at twenty?

## Try the [prepared program](056-automated-testing.py)

After lesson 055, use the current development tree. All commands here start at the student repository root in PowerShell or a POSIX shell. Run `uv sync --locked` once.

When the test expects six, which inputs would you inspect before changing the multiplication?

```
uv run --locked python sections/10-professional-python/056-automated-testing.py
```

```text
6
```

Expect three passing cases after 6. Timing varies.

## Investigate

sections/10-professional-python/056-automated-testing.py, line 10 in price, at `return n * int(os.environ.get("PRICE", "2"))`. Inspect `n`. Expect 2 on the first call. Test collection can revisit the calculation. At the return we can see the quantity. For the two-item case, follow the prepared setting back to the test. The temporary receipt is read back as text. That makes this check a little wider than a pure arithmetic test. If the calculation was right and the assertion failed, we'd inspect the writing and reading next.

Inspect existing values. Calling a method in a watch may repeat a write or consume an iterator.

## Beyond the example

Essential · Parametrization separates examples from the test body. tmp_path supplies a distinct directory and monkeypatch restores changes. pytest.raises should surround only the operation expected to fail. Use a fixture when several tests need the same setup. Keep an ordinary local variable for a single straightforward value.

Predict which case fails if someone removes the negative guard. Explain why the zero quantity still passes.

### Further reading

Mock a boundary when the real dependency is slow or variable. For a simple local calculation use the real function. An intentionally failing expectation belongs in an isolated demonstration outside routine test discovery.

From the student root run `uv run --locked pytest -q sections/10-professional-python/investigations/receipt_failure.py`. This **intentional failure** is outside automatic discovery. Expect 6 versus 4. Run the explicit pytest command with --pdb and use p actual, p expected, then q. The failed assertion in test_stale_total is the frame where both values are available. The fixture uses a rate of three. Compare with the passing case in 056-automated-testing.py. No source edits are needed.

## Independent practice

Write checks for a shipping fee. The supplied runner will give you several implementations. Can your checks catch the one that's wrong only when the order reaches twenty?

Read the [requirements](assignments/056/README.md), edit the [starter](assignments/056/starter/task.py) and inspect the [checks](assignments/056/tests/test_056.py). Run `uv run --locked python sections/10-professional-python/assignments/056/tests/test_056.py`. Expect a failing check before your work and All checks passed afterwards. Then compare the [reference](assignments/056/solution/task.py) and [explanation](assignments/056/solution/README.md).

[Section project](../../capstone/README.md) · [Course index](../../README.md)
