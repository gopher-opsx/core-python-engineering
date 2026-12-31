# Object-Oriented Asset Management System | Solution walkthrough

## The register after each event

```text
event           C.available     B.available
register C         True           absent
register B         True           True
borrow C           False          True
keys still present: C, B       solve -> ["B"]
```

The asset codes are dictionary keys. Borrowing changes the stored object. The report filters entries without deleting them.

Asset stores availability. Register enforces uniqueness and legal transitions before changing any record. The report reads the mapping without altering ownership.

Trace the example by hand before trying a different case.

Register C and B then borrow C. The report is ["B"]. Returning C restores both.
