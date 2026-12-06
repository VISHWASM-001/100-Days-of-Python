def sockMerchant(n, ar):
    
    freq_count = {}
    pair_count = 0
    for i in ar:
        freq_count[i] = freq_count.get(i,0)+1
        
    for i in freq_count.values():
        pair_count+=i//2
        
    return pair_count 
Approach 1: Frequency Dictionary
- Time Complexity: O(n + k) ≈ O(n)
- Space Complexity: O(k)

def sockMerchant(n, ar):
    socks = set()
    
    count = 0
    for i in ar:
        if i in socks:
            count+=1
            socks.remove(i)
        else:
            socks.add(i)
            
    return count 
Approach 2: Set
- Time Complexity: O(n)
- Space Complexity: O(k)
