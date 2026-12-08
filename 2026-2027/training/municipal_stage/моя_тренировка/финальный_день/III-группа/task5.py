p = [0] + list(map(int, input().split()))

results = []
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

    results.append((propability, bits))

results.sort()
for _, answer in results:
    print(answer)
