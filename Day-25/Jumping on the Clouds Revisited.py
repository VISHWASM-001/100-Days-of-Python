def jumpingOnClouds(c, k):
    energy = 100
    i = 0
    while True:
        i = (i + k) % len(c)
        energy -= 1 + 2 * c[i]
        if i == 0:
            return energy

# Worst-case Time Complexity: O(n)
# Space Complexity: O(1)
