# Price lookup

Strip whitespace and uppercase the request once. The prepared catalogue uses canonical keys. A dictionary lookup can then preserve a stored zero and reserve None for a miss. Avoid using or to choose a fallback because zero is falsey.
