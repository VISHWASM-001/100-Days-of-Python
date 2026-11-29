def countingValleys(steps, path):
    level = 0
    count = 0

    for i in path:

        if i == "U":
            level += 1

            if level == 0:
                count += 1

        elif i == "D":
            level -= 1

    return count
