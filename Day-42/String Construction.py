def stringConstruction(s):
    unique = set()
    
    
    for i in s:
        if i not in unique:
            unique.add(i)
    
    
    return len(unique)


# Time Complexity: O(n)
# Space Complexity: O(k), O(1) for lowercase English letters
