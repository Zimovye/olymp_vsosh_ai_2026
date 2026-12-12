difference = 110

is_find = False
for a in range(2, difference + 1):
    b = 1
    while a**b - a * b <= difference:
        correct = a**b
        model = a * b
        if correct - model == difference:
            print(model)
            is_find = True
            break
        b += 1
    if is_find:
        break
