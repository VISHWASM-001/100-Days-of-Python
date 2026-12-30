
def caesarCipher(s, k):
    lower = "abcdefghijklmnopqrstuvwxyz"
    upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    ans = ""

    for i in s:
        if i in lower:
            ans += lower[(lower.index(i) + k) % 26]

        elif i in upper:
            ans += upper[(upper.index(i) + k) % 26]

        else:
            ans += i

    return ans
# Time Complexity: O(n)
# Space Complexity: O(n)  
  
  

  
        
