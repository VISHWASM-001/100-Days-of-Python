
def minimumNumber(n, password):
    special_characters = "!@#$%^&*()-+"

    length_missing = 0

    if n < 6:
        length_missing = 6 - n

    num = False
    lower = False
    upper = False
    special = False

    for i in password:
        if i.islower():
            lower = True
        elif i.isupper():
            upper = True
        elif i in special_characters:
            special = True
        elif i.isdigit():
            num = True

    count = 0

    if num == False:
        count += 1
    if lower == False:
        count += 1
    if upper == False:
        count += 1
    if special == False:
        count += 1

    return max(length_missing, count)  
