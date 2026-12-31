# Modular Business Order Processing Engine | Solution walkthrough

## Where the deduction belongs

```text
line_cost(350, 2) = 700   line_cost(100, 1) = 100
                       \  /
                   subtotal = 800
discount(800) -> deduction = 80
solve returns 800 - 80 = 720
```

The generator expression feeds line costs into sum one at a time. An ordinary loop can compute the same subtotal. The discount runs once.

line_cost validates before multiplication. solve sums validated lines and calls its policy just once. It can check that deduction against the whole subtotal before subtracting. Neither helper needs a printer or a global discount setting.

Trace the example by hand before trying a different case.

For [(350,2),(100,1)] the subtotal is 800. A discount of one tenth rounded down gives a result of 720. A discount of zero returns 800.
