# Type Conversion, Bytes and Encoding

## Four characters occupy five bytes

```text
text      c     a     f     U+00E9
          |     |     |        |
UTF-8     63    61    66    C3 A9   (hex bytes)
```

The last character is an e with an acute accent. Here it's written as one character. Its two byte positions explain why counting the message and counting the stored bytes give different answers.

### Check the prediction

```text
len(text) = 4                len(payload) = 5
payload.decode("utf-8") == text -> True
```

U+00E9 denotes the final character. Byte labels are hexadecimal. The round trip checks that decoding recovers the original text.

**Try it independently.** Which conversion must happen before a meter reading can be added?

## Essential

Text is a sequence of Unicode code points. UTF-8 turns text into bytes for transfer. Decode with the encoding used by the sender. len on bytes measures payload size.

Run [the short example](focus/wire.py) from the repository root with `uv run --locked python sections/02-objects-types-operators/focus/wire.py`. Predict the result first. In VS Code break at `print("Bytes:", len(payload))` and inspect `payload` before stepping. If the value surprises you, trace its inputs back one statement.

## Optional deeper study

A decoding error can indicate the wrong encoding or incomplete data. Silently dropping bytes can corrupt a record. Numeric conversion and character decoding are separate steps.

Try this in a personal copy: Try an ASCII-only city and then a city containing several accented letters. Compare the two lengths.

[Full original demonstration](012-conversion-and-encoding.py) · [Independent task](assignments/012/README.md) · [Python 3.14 reference](https://docs.python.org/3.14/library/codecs.html)

## Practice route

From the student root run `uv run --locked python sections/02-objects-types-operators/focus/wire.py`. Read the [brief](assignments/012/README.md), edit the [starter](assignments/012/starter/task.py) and run `uv run --locked python sections/02-objects-types-operators/assignments/012/tests/test_012.py` from that same root. Expect an initial failure, then All checks passed. After your attempt compare the [reference](assignments/012/solution/task.py) and [walkthrough](assignments/012/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
