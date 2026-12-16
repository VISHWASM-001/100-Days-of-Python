def insertionSort1(n, arr):
    key = arr[n-1]
    j = n-2

    while j >= 0 and arr[j] > key:
        arr[j+1] = arr[j]
        j -= 1
        print(*arr)

    arr[j+1] = key
    print(*arr)
