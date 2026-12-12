from fractions import Fraction

y = [1, 2, 3, 9, 10, 10]

print("c1 | L1 | L2")
# for c in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]:
for c in range(1, max(y) + 1):
    l1 = 0
    l2 = 0

    for num in y:
        l1 += abs(num - c)
        l2 += (num - c) ** 2

    print(f"{c} | {l1} | {l2}")

y_sorted = sorted(y)
n = len(y)

c1 = y_sorted[n // 2 - 1]
print(c1)

c2 = Fraction(sum(y), n)
print(c2)
