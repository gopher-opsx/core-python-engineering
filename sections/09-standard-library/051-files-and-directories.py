from pathlib import Path
import tempfile
import shutil
import os
import sys

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    inbox = root / "inbox"
    inbox.mkdir()
    note = inbox / "list.txt"
    with note.open("w", encoding="utf8") as stream:
        stream.write("tea")
    copy = shutil.copyfile(note, root / "backup.txt")
    note.unlink()
    try:
        note.read_text(encoding="utf8")
    except FileNotFoundError:
        recovered = copy.read_text(encoding="utf8")
        print(recovered, os.path.isfile(copy), bool(sys.executable))
print(root.exists())
