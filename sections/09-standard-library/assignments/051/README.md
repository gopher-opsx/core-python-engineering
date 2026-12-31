# Reading shelf

Given a Path, return sorted names of direct nonempty .txt files. Ignore directories and nested files. An absent shelf gives []. For b.txt containing tea and empty a.txt return ['b.txt'].

### Example

If a.txt is empty and z.txt is a directory, neither is a reading. A missing directory gives an empty list.

## Your work

Implement [solve](starter/task.py). The runner and fixture setup are supplied. Use pathlib.Path and add any required imports. Choose the data structures and error paths. Sketch a second edge case before running [the checks](tests/test_051.py).

## Verification from the student repository root

Run `uv run --locked python sections/09-standard-library/assignments/051/tests/test_051.py`. Expect a placeholder failure first, then All checks passed. Stop before the return and compare the first failing input with your prediction. Avoid evaluating calls or consuming iterators in Watches.

## Prepared API notes

Path.iterdir() visits immediate children. A child has a name and suffix. is_file() distinguishes regular files, and stat().st_size gives the byte count. Check the directory before iterating. These are the only new filesystem operations needed.

## Optional hint

Check the file kind before measuring size.

## After attempting

Compare [solution](solution/task.py) and [reasoning](solution/README.md). From the same root run `uv run --locked pytest -q sections/09-standard-library/assignments/051/tests/test_051.py` for the independent reference.


[Back to lesson 051](../../guide-051.md)
