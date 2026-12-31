# Reasoning

Combine page counts before converting to a percentage. The goal stays fixed. Report cumulative reading progress. Pages counts only today's work. Previous counts earlier pages towards the same positive goal. Return the percentage completed, preserving fractional progress and any excess. Three today and two earlier towards eight give 62.5. Twelve today and none earlier towards ten give 120.0.

Follow the [implementation](task.py) with the first sample, then change just the last argument. Explain the new answer before reading the [checks](../tests/test_005.py).
