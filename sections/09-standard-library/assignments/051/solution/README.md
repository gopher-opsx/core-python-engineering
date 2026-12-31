# Reading shelf

The initial directory check handles a missing shelf. iterdir visits only immediate children. Testing is_file before stat avoids counting folders by their storage size. Sorting makes the result independent of the file system’s enumeration order.

If a.txt is empty and z.txt is a directory, neither is a reading. A missing directory gives an empty list. Compare [the implementation](task.py) with [the checks](../tests/test_051.py).
