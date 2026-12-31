# Extensible Data Processing Pipeline | Solution walkthrough

## Assemble first, pull later

```text
registration    stages maps names to functions
assembly        rows -> trim -> keep -> upper -> stream
demand          list(stream) asks upstream for each result

" tea " -> "tea" -> kept    -> "TEA"
" "     -> ""    -> dropped
result ["TEA"]
```

The upper stage sees only the surviving item. The two rows describe values on demand, not intermediate materialized lists.

Each stage receives the previous iterable and returns a lazy transformation. A local registry lookup selects the next operation. Only the caller materializes results.

Trace the example by hand before trying a different case.

Apply strip, nonempty and upper to spaced tea and a blank to get ["TEA"].
