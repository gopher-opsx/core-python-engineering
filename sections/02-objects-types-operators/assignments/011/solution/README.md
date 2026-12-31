# Preserve a training plan | Solution walkthrough

A shallow copy would still share the day lists. Deep copying before the edit preserves both day lists independently of the live plan.

Trace the example by hand before trying a different case.

For [["run"], ["swim"]] expect the original two days in the returned backup and "stretch" added only to the live first day.
