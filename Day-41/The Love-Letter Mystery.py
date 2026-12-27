def theLoveLetterMystery(s):
    count = 0

    i = 0
    j = len(s) - 1

    while i < j:
        c = abs(ord(s[i]) - ord(s[j]))
        count += c

        i += 1
        j -= 1

    return count
# Time Complexity: O(n)
# Space Complexity: O(1)
# Pattern: Two Pointers
