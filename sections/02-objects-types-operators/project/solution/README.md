# Resource Usage and Pricing Calculator | Solution walkthrough

## The flag controls the charge

```text
hours    allowance    over       difference x flag x rate
13       10           True       3 x 1 x 25 = 75
 8       10           False     -2 x 0 x 25 =  0   comparison case
driver output: STUDIO 75 cents over=True
```

The second row is a hand check. The prepared driver runs the first row. The over flag also appears in the report.

The input is text so conversion happens before comparison. The flag is false at the allowance. Multiplication by False contributes zero. An uppercase label leaves the original account unchanged.

Trace the example by hand before trying a different case.

solve("studio", "13", 10, 25) returns "STUDIO 75 cents over=True". At or below ten hours expect zero cents and over=False.
