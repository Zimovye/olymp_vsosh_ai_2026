p = [0] + list(map(int, input().split()))

result = []
for num in range(8):
    code = format(num, "03b")

    node = 1
    probability = 1

    for bit in code:
        if bit == "0":
            probability *= p[node]
            node = 2 * node
        else:
            probability *= 100 - p[node]
            node = 2 * node + 1

    result.append((probability, code))

result.sort()

for _, answer in result:
    print(answer)
