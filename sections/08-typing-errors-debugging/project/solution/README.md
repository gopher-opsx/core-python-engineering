# Validated Configuration and Error Reporting System | Solution walkthrough

## One loop with two destinations

```text
row 0 -> Worker.model_validate -> model_dump
         accepted = [{"name": "A", "workers": 2}]
row 1 -> ValidationError -> location ("workers",)
         issues = [(1, "workers")]
return accepted, issues
```

At the return, compare accepted with issues. Validation errors stay local to a row, so a later success would still be processed.

A model defines the boundary once. Catch validation errors per row and extract locations so another valid row can still succeed.

Trace the example by hand before trying a different case.

Rows with workers 2 and 0 keep the first and flag (1, "workers").
