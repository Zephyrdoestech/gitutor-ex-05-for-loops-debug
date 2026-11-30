def sum_inclusive(n: int) -> int:
    """Return the sum of integers from 1 through n inclusive."""
    # Bugs: range(1, n) misses n, and total is reset inside the loop.
    total = 0
    for value in range(1, n):
        total = 0
        total += value
    return total
