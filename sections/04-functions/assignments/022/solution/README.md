# Build a savings rule | Solution walkthrough

Each call to the outer function binds a fresh goal. The inner function reads that goal when it receives a balance.

Trace the example by hand before trying a different case.

With small = solve(50) and big = solve(80), small(60) is True and big(60) is False.
