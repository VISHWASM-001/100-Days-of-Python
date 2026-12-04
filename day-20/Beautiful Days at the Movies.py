def beautifulDays(i, j, k):
    count = 0

    for i in range(i, j + 1):
        n = i
        rev = 0

        while n != 0:
            rem = n % 10
            rev = (rev * 10) + rem
            n //= 10

        if abs(i - rev) % k == 0:
            count += 1

    return count
Time complexity	O(n × d)	
Auxiliary space	O(1)	

def beautifulDays(i, j, k):
    count = 0

    for n in range(i, j + 1):
        rev = int(str(n)[::-1])

        if abs(n - rev) % k == 0:
            count += 1

    return count
Time complexity	O(n × d)
Auxiliary space		O(d)  
  
  
