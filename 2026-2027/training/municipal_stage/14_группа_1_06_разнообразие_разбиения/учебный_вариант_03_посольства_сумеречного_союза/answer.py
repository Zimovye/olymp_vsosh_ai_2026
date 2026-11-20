from collections import Counter
from fractions import Fraction

n, k = map(int, input().split())
sizes = Counter()
ones = Counter()

for _ in range(n):
    x, y, w = map(int, input().split())
    sizes[x] += 1 * w
    ones[x] += y * w

total_ones = sum(ones.values())
W = sum(sizes.values())
left_sizes = 0
left_ones = 0

best_t = 0
best_score = Fraction(-1)
for t in sorted(sizes):
    left_sizes += sizes[t]
    left_ones += ones[t]
    right_size = W - left_sizes
    right_ones = total_ones - left_ones
    if right_size < k or left_sizes < k:
        continue
    if right_size == 0:
        continue
    p_left = Fraction(left_ones, left_sizes)
    p_right = Fraction(right_ones, right_size)
    score = min(p_left * (1 - p_left), p_right * (1 - p_right))
    if score > best_score:
        best_score = score
        best_t = t

if best_score < 0:
    print("NO")
else:
    print(best_t)
