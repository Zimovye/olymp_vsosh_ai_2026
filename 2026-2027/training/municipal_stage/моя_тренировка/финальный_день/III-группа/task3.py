from fractions import Fraction

y = [1, 2, 3, 9, 10, 10]

print("c1 | L1 | L2")
for c1 in range(max(y) + 1):
    l1 = 0
    l2 = 0
    for value in y:
        l1 += abs(value - c1)
        l2 += (value - c1) ** 2
    print(f"{c1} | {l1} | {l2}")

y_sorted = sorted(y)
n = len(y)

c1 = y_sorted[n // 2 - 1]
print(c1)

c2 = Fraction(sum(y), n)
print(c2)
