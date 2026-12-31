# Inventory Analysis and Reporting System | Solution walkthrough

## Three rows become two keys

```text
totals after each row
{tea: 2} -> {tea: 2, rice: 0} -> {tea: 5, rice: 0}
                                    |          |
low:     recorded and below 5 -----------------+-> ["rice"]
missing: expected - recorded --------------------> ["oil"]
```

Names in the sketch are strings. The test for low stock is strictly below five. Tea is exactly at the threshold.

A dictionary holds the running sum per name. Each row contributes once. A filtered list compares completed totals to the minimum. A set difference compares the catalog to observed keys. Sorting both result lists avoids relying on set iteration order.

Trace the example by hand before trying a different case.

Rows [("tea",2),("rice",0),("tea",3)], expected {"tea","rice","oil"}, minimum 5 produce ({"tea":5,"rice":0}, ["rice"], ["oil"]).
