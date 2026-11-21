from collections import Counter
from fractions import Fraction


n, k, d, A1, B1, A2, B2 = map(int, input().split())
sizes = Counter()
ones = Counter()

zones = [(A1, B1), (A2, B2)]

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

dates = sorted(sizes)
sections = []
for i, t in enumerate(dates[:-1]):
    next_date = dates[i + 1]
    left_size += sizes[t]
    left_ones += ones[t]
    right_size = total_size - left_size
    right_ones = total_ones - left_ones

    # Начало участка может быть не кратно d, а внутри могут быть нужные деления.
    if right_size < k or left_size < k:
        continue

    curr_sections = [(t, next_date - 1)]
    for A, B in zones:
        next_sections = []
        for left_sec, right_sec in curr_sections:
            # Пока вычитаем зоны на целочисленной шкале, без округления.
            if left_sec < A:
                next_sections.append((left_sec, min(right_sec, A - 1)))
            if right_sec > B:
                next_sections.append((max(left_sec, B + 1), right_sec))
        curr_sections = next_sections

        if len(curr_sections) == 0:
            break

    # В каждой разрешённой части оставляем только деления с шагом d.
    rounded_sections = []
    for left_sec, right_sec in curr_sections:
        first = left_sec
        if first % d != 0:
            # Двигаемся вправо до следующего кратного, не выходим за левую границу.
            first += d - first % d
        # Двигаемся влево до кратного, не выходим за правую границу.
        last = right_sec - right_sec % d

        if len(dates) <= 10:
            print("Отладка: часть", (left_sec, right_sec),
                  "первое деление", first, "последнее", last)

        # Например, в [1, 8] при d=10 нет ни одного деления: first=10, last=0.
        if first <= last:
            rounded_sections.append((first, last))
    curr_sections = rounded_sections

    # Без допустимых делений оценка участка не участвует в выборе максимума.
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

    if len(dates) <= 10:
        print("Отладка: деления", curr_sections, "оценка", score,
              "лучшая пока", best_score)

merged_sections = []
for left_sec, right_sec in sections:
    # Соседние деления шкалы отличаются на d, даже если между ними есть другие числа.
    if len(merged_sections) > 0 and (left_sec - merged_sections[-1][1] == d):
        merged_sections[-1] = (merged_sections[-1][0], right_sec)
    else:
        merged_sections.append((left_sec, right_sec))

if len(merged_sections) == 0:
    print("NO")
else:
    print(len(merged_sections))
    for left_sec, right_sec in merged_sections:
        print(left_sec, right_sec)
