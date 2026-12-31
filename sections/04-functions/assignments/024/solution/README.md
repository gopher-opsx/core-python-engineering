# Sum the digits on a parcel | Solution walkthrough

The remainder by ten gives the last digit. Floor division drops that digit. The smaller call supplies the rest of the sum.

Trace the example by hand before trying a different case.

solve(507) returns 12. solve(0) returns 0.
