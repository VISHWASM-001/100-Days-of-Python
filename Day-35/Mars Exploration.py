
def marsExploration(s):
    original = "SOS" * (len(s) // 3)
    
    count = 0
    
    for i in range(len(s)):
        if original[i] != s[i]:
            count += 1
    return count  
