def gemstones(arr):
    ans = 0

    for i in range(ord('a'), ord('z') + 1):
        char = chr(i)
        count = 0

        for s in arr:
            if char in s:
                count += 1

        if count == len(arr):
            ans += 1

    return ans


# Approach: Fixed Alphabet Traversal
# Time Complexity: O(26 * n * m) = O(n * m)
# Space Complexity: O(1)

# n = Number of strings
# m = Maximum length of a string
# Pattern: Alphabet Traversal + Membership Checking
