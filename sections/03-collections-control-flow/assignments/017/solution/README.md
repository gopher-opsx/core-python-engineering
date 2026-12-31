# Classify deliveries | Solution walkthrough

Timing uses ordered thresholds. Storage uses a literal pattern. The decisions stay independent so an urgent delivery still receives a storage location.

Trace the example by hand before trying a different case.

solve("cold", 60) returns ("chiller","late").
