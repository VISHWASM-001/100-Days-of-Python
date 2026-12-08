def icecreamParlor(m, arr):
    seen = {}
    for i, value in enumerate(arr):
        remaining = m - value
        if remaining in seen:
            return [seen[remaining], i + 1]
        seen[value] = i + 1

# Expected Time Complexity: O(n)
# Space Complexity: O(n)
