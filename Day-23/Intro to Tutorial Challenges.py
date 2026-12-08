def introTutorial(V, arr):
    i = 0
    j = len(arr) - 1
    while i <= j:
        mid = (i + j) // 2
        if arr[mid] == V:
            return mid
        elif arr[mid] > V:
            j = mid - 1
        else:
            i = mid + 1
    return -1

# Time Complexity: O(log n)
# Space Complexity: O(1)
