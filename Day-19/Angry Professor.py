def angryProfessor(k, a):
    # Write your code here
    
    counter = 0
    
    for i in a:
        if i <= 0:
            counter += 1
            
    if counter >= k:
        return "NO"
    else:
        return "YES"
