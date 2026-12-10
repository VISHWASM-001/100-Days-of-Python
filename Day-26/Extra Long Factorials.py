def extraLongFactorials(n):
    # Write your code here
    fact = 1
    for i in range(n,0,-1):
        fact = fact * i
        
    print(fact)
