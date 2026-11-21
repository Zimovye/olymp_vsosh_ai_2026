from collections import Counter
from fractions import Fraction

n, k, A1, B1, A2, B2 = map(int, input().split())

# Для десяти зон здесь будет десять пар; цикл ниже останется тем же.
zones = [(A1, B1), (A2, B2)]

sizes = Counter()
ones = Counter()
for _ in range(n):
    x, y, w = map(int, input().split())
    sizes[x] += 1 * w
    ones[x] += y * w

total_size = sum(sizes.values())
total_ones = sum(ones.values())
left_size = 0
left_ones = 0

best_t = 0
best_score = Fraction(-1)
lvls = sorted(sizes)
sections = []
for i, t in enumerate(lvls[:-1]):
    next_lvl = lvls[i + 1]
    left_size += sizes[t]
    left_ones += ones[t]
    right_size = total_size - left_size
    right_ones = total_ones - left_ones

    if right_size < k or left_size < k:
        continue

    curr_sections = [(t, next_lvl - 1)]
    for A, B in zones:
        next_sections = []
        for left_sec, right_sec in curr_sections:
            if left_sec < A:
                next_sections.append((left_sec, min(right_sec, A - 1)))
            if right_sec > B:
                next_sections.append((max(left_sec, B + 1), right_sec))
        curr_sections = next_sections

        if len(curr_sections) == 0:
            break

    if len(curr_sections) == 0:
        continue

    p_left = Fraction(left_ones, left_size)
    p_right = Fraction(right_ones, right_size)
    score = min(p_left * (1 - p_left), p_right * (1 - p_right))

    # А если бы зон было больше? - слишком большое условие какое-то
    if score > best_score:
        best_score = score
        best_t = curr_sections[0][0]
        sections.clear()

    # А если бы зон было больше? - слишком большое условие какое-то
    if score == best_score:
        for left_sec, right_sec in curr_sections:
            sections.append((left_sec, right_sec))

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
