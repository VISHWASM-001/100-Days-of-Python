def utopianTree(n):
    # Write your code here
    height = 1
    for i in range(1,n+1):
        if i%2!=0:
            height = height * 2
        else:
            height = height + 1
    return height 