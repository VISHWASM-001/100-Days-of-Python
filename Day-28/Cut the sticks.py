def cutTheSticks(arr):
    result = []

    while arr != []:
        count = 0
        cut = min(arr)

        for i in range(len(arr)):
            arr[i] -= cut
            count += 1

        arr = [i for i in arr if i != 0]

        result.append(count)

    return result
 
# Time Complexity: O(n²)
# Auxiliary Space Complexity: O(n)


# Time Complexity: O(n²)
# Auxiliary Space Complexity: O(1)

def cutTheSticks(arr):
    result = []

    while arr:
        count = 0
        cut = min(arr)

        for i in range(len(arr)):
            arr[i] -= cut
            count += 1

        for i in range(len(arr)-1, -1, -1):
            if arr[i] == 0:
                arr.pop(i)

        result.append(count)

    return result
      

    return result
