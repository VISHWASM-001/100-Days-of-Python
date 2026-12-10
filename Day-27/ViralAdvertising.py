def viralAdvertising(n):
    total = 0
    shared = 5

    for i in range(n):
        liked = shared // 2
        total += liked
        shared = liked * 3

    return total
