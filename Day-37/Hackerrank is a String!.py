def hackerrankInString(s):
    target = "hackerrank"
    index = 0
    
    if len(s) < len(target):
        return "NO"
        
    for i in s:
        if index >= len(target):
            break
        
        if i == target[index]:
            index+=1
    if index == len(target):
            return ("YES")
    else:
            return ("NO")     
# Time Complexity: O(n)
# Space Complexity: O(1)
# Pattern: Two Pointers (Subsequence Matching)
