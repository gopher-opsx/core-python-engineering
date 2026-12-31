# 051 | Files, Directories and Operating System Interaction

## Section 09 · What survives each boundary?

```text
051 paths and handles -> 052 parsed rows and settings
053 group records     -> 054 check process and HTTP results
055 transaction       -> commit all changes or roll back
```

The project combines room visits before testing a threshold. First let's see which copy of a file survives deletion.

Someone clears the shopping list after making a backup. Can we still read what was on it? Let's try the recovery in a disposable directory so nothing on your desk is at risk.

## The file handle and the directory have different lifetimes

```text
root/  (temporary)
+-- inbox/list.txt   note   write "tea" -> close stream
+-- backup.txt       copy   created by copyfile after close
```

Closing the writing handle is the first ending in this picture. The backup is made after that. Which file could we still read if the original name disappeared before the directory was cleaned up?

### Check the prediction

```text
note.unlink() -> reading note raises FileNotFoundError
handler reads copy -> recovered = "tea"
exit TemporaryDirectory -> root.exists() is False
```

The tree shows the moment just after copying. After deletion the backup is independent. Neither file survives the temporary directory.

**Try it independently.** How would a directory named z.txt affect a test based only on suffix?

## Try the [prepared program](051-files-and-directories.py)

After lesson 050, use the current development tree. All commands here start at the student repository root in PowerShell or a POSIX shell. Run `uv sync --locked` once.

After we remove the original, which path can still supply the word tea?

```
uv run --locked python sections/09-standard-library/051-files-and-directories.py
```

```text
tea True True
False
```



## Investigate

sections/09-standard-library/051-files-and-directories.py, line 20 in <module>, at `print(recovered, os.path.isfile(copy), bool(sys.executable))`. Inspect `recovered`. Expect 'tea'. The read through note fails exactly where we expected. The handler reads through copy instead. Look at recovered and compare the two paths. They shared the same starting folder, but they point to different files. A second variable referring to note wouldn't have protected us. Copying the contents did.

Inspect existing values. Calling a method in a watch may repeat a write or consume an iterator.

## Beyond the example

Essential · Path joins handle platform separators. Use an explicit encoding for shared text. shutil.copyfile copies bytes. A missing file and a permission failure need different responses. Avoid a separate existence check as a guarantee that a later open will succeed.

Compare the lifetime of stream with the lifetime of root. Which block has to end before the copy is made?

### Further reading

Text mode uses an encoding. For arbitrary binary data use binary mode or a copying utility. sys.executable identifies the interpreter, not the working directory. Use Path.cwd() when diagnosing a relative path.



## Independent practice

Scan a shelf of text files. One folder has a name ending in dot txt. How will you keep it out of the list without opening every file?

Read the [requirements](assignments/051/README.md), edit the [starter](assignments/051/starter/task.py) and inspect the [checks](assignments/051/tests/test_051.py). Run `uv run --locked python sections/09-standard-library/assignments/051/tests/test_051.py`. Expect a failing check before your work and All checks passed afterwards. Then compare the [reference](assignments/051/solution/task.py) and [explanation](assignments/051/solution/README.md).

[Section project](project/README.md) · [Course index](../../README.md)
