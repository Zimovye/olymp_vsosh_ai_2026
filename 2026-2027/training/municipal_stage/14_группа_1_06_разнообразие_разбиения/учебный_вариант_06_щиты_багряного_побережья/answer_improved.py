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

    # У всего участка одна оценка; сначала оставим только разрешённые части.
    curr_sections = [(t, next_lvl - 1)]
    for A, B in zones:
        next_sections = []
        for left_sec, right_sec in curr_sections:
            # Сохраняем части ниже и выше очередной запрещённой зоны.
            if left_sec < A:
                next_sections.append((left_sec, min(right_sec, A - 1)))
            if right_sec > B:
                next_sections.append((max(left_sec, B + 1), right_sec))
        # Следующую зону вычитаем из оставшихся частей, а не из исходного участка.
        curr_sections = next_sections

        if len(lvls) <= 10 and len(zones) <= 10:
            print(
                "Отладка: участок",
                (t, next_lvl - 1),
                "после зоны",
                (A, B),
                "осталось",
                curr_sections,
            )

        if len(curr_sections) == 0:
            break

    # Полностью запрещённый участок не участвует в выборе максимума.
    if len(curr_sections) == 0:
        continue

    p_left = Fraction(left_ones, left_size)
    p_right = Fraction(right_ones, right_size)
    score = min(p_left * (1 - p_left), p_right * (1 - p_right))

    if score > best_score:
        best_score = score
        best_t = curr_sections[0][0]
        sections.clear()

    if score == best_score:
        for left_sec, right_sec in curr_sections:
            sections.append((left_sec, right_sec))

    if len(lvls) <= 10 and len(zones) <= 10:
        print("Отладка: оценка", score, "лучшая пока", best_score)

merged_sections = []
for left_sec, right_sec in sections:
    # Здесь уже только разрешённые части; соседство не перескакивает через запрет.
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
