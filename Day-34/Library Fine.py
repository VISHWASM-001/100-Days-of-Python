
def libraryFine(d1, m1, y1, d2, m2, y2):

    if y1 > y2:
        return 10000

    elif y1 == y2 and m1 > m2:
        result = m1 - m2
        return result * 500

    elif y1 == y2 and m1 == m2 and d1 > d2:
        result = d1 - d2
        return 15 * result

    return 0 
