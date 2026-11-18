from collections import defaultdict

n = int(input())
p = [0] + list(map(int, input().split()))
d = list(map(int, input().split()))

routs = [format(i, f"0{n}b") for i in range(2**n)]

path = defaultdict(int)
for number, idx in enumerate(d):
    code = routs[number]
    node = 1
    propability = 1
    form = 0  # человеческий облик

    for bit in code:
        if bit == "0":
            propability *= p[node]
            node = 2 * node
        else:
            propability *= 100 - p[node]
            node = 2 * node + 1
            form = 1 - form

    path[(idx, form)] += propability

path_unique = []
for (idx, form), propability in path.items():
    path_unique.append((propability, idx, form))
path_unique.sort()

print(len(path))
for propability, idx, form in path_unique:
    print(idx, form, propability)
