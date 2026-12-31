# Booking interface | Solution walkthrough

The slash protects the first position. The star makes seats explicit when overridden. Python rejects unsupported calls before entering the body.

Trace the example by hand before trying a different case.

solve(3) returns 12. solve(3, seats=2) returns 6. Reject solve(3, 2) and solve(tables=3).
