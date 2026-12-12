p = [0] + list(map(int, input().split()))

answers = []
for num in range(2**3):
    bits = format(num, "03b")
    propability = 1
    node = 1

    for bit in bits:
        if bit == "0":
            propability *= p[node]
            node = 2 * node
        else:
            propability *= 100 - p[node]
            node = 2 * node + 1

    answers.append((propability, bits))

answers.sort()
for _, answer in answers:
    print(answer)
