# Relay results | Solution walkthrough

The starred target absorbs only the unclaimed names. The endpoint names stay scalar while the middle always has list form.

Trace the example by hand before trying a different case.

solve(("Jo", "Sam", "Li")) returns ("Jo to Li", ["Sam"]). A two-person relay has an empty middle list.
