def minimumDistances(a):
    min_dist = float("inf")

    for i in range(len(a)):
        for j in range(i + 1, len(a)):
            if a[i] == a[j]:
                min_dist = min(min_dist, j - i)

    return min_dist if min_dist != float("inf") else -1
