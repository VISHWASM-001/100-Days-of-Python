def pangrams(s):
    fre = {}

    for i in s.lower():
        if i.isalpha():
            fre[i] = fre.get(i, 0) + 1

    if len(fre) == 26:
        return "pangram"

    return "not pangram" 


def pangrams(s):
    letters = set(s.lower())
    letters.discard(" ")

    if len(letters) == 26:
        return "pangram"

    return "not pangram"

# Complexity	
# Dictionary	Time	O(n)
# Set Time	O(n)
# Auxiliary space	O(1)*	O(1)*
