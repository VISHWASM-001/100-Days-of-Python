def funnyString(s):
    n = len(s)

    for i in range(n // 2):
        left = abs(ord(s[i]) - ord(s[i + 1]))
        right = abs(ord(s[n - 1 - i]) - ord(s[n - 2 - i]))

        if left != right:
            return "Not Funny"

    return "Funny"
# Time Complexity: O(n)
# Space Complexity: O(1)


def funnyString(s):
    r = s[::-1]
    s_list = [] 
    for i in s:
        s_list.append(ord(i))
    r_list = [] 
    for i in r:
        r_list.append(ord(i))
        
        
    s_diff = []
    r_diff = []

    for i, j in zip(s_list, s_list[1:]):
        s_diff.append(abs(i - j))

    for i, j in zip(r_list, r_list[1:]):
        r_diff.append(abs(i - j))

    return "Funny" if s_diff == r_diff else "Not Funny"


# Time Complexity: O(n)
# Space Complexity: O(n)
