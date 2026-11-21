from collections import Counter
from fractions import Fraction

n, k, A, B = map(int, input().split())
sizes = Counter()
ones = Counter()

for _ in range(n):
    x, y, w = map(int, input().split())
    sizes[x] += 1 * w
    ones[x] += y * w

total_ones = sum(ones.values())
total_size = sum(sizes.values())
left_size = 0
left_ones = 0

best_t = 0
best_score = Fraction(-1)
heights = sorted(sizes)
sections = []
for i, t in enumerate(heights[:-1]):
    next_height = heights[i + 1]
    left_size += sizes[t]
    left_ones += ones[t]
    right_size = total_size - left_size
    right_ones = total_ones - left_ones

    if right_size < k or left_size < k:
        continue

    p_left = Fraction(left_ones, left_size)
    p_right = Fraction(right_ones, right_size)
    score = min(p_left * (1 - p_left), p_right * (1 - p_right))

    if score > best_score and (t < A or next_height - 1 > B):
        best_score = score
        best_t = t
        sections.clear()

    if score == best_score:
        if t < A:
            sections.append((t, min(next_height - 1, A - 1)))

        if next_height - 1 > B:
            sections.append((max(B + 1, t), next_height - 1))


merged_sections = []
for left_sec, right_sec in sections:
    if len(merged_sections) > 0 and left_sec - merged_sections[-1][1] == 1:
        merged_sections[-1] = (merged_sections[-1][0], right_sec)
    else:
        merged_sections.append((left_sec, right_sec))

if len(merged_sections) == 0:
    print("NO")
else:
    print(len(merged_sections))
    for l_sec, r_sec in merged_sections:
        print(l_sec, r_sec)
