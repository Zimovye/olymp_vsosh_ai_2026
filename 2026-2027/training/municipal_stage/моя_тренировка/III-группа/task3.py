from fractions import Fraction

y = [1, 2, 3, 9, 10, 10]

print("c | L1 | L2")
for c in range(1, 11):
    l1 = l2 = 0
    for value in y:
        l1 += abs(value - c)
        l2 += (value - c) ** 2
    print(f"{c} | {l1} | {l2}")

y_sorted = sorted(y)
n = len(y_sorted)

c1 = y_sorted[(n - 1) // 2]
c2 = Fraction(sum(y), n)

print(c1)
print(c2)
