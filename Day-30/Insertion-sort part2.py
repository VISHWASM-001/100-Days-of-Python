def insertionSort2(n, arr):
    
    for i in range(1,n):
        
        key = arr[i]
        j=i-1
        
        while j>=0 and arr[j] > key:
            arr[j+1] = arr[j]
            j-=1
        
    
        arr[j+1] = key
        for i in arr:
            print(i, end=" ")
        print()



Time complexity of your code: O(n²)
- Best case: O(n²) (because of the printing loop)
- Average case: O(n²)
- Worst case: O(n²)
Auxiliary space complexity: O(1)
