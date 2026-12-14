def runningTime(arr):
    count = 0

    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] > arr[j]:
                count += 1

    return count          
Complexity
- Time complexity: O(n²)
- Space complexity: O(1)
