def two_sum(numbers, target):
    """Return the positions of the two numbers that add up to target."""
    seen = {}
    for i, number in enumerate(numbers):
        partner = target - number
        if partner in seen:
            return [seen[partner], i]
        seen[number] = i
