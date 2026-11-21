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
total_size = sum(sizes.values())
left_size = 0
left_ones = 0

best_score = Fraction(-1)
sections = []
dates = sorted(sizes)

# У последней даты нет следующей, а справа от неё уже нет участников.
for i, t in enumerate(dates[:-1]):
    next_date = dates[i + 1]
    left_size += sizes[t]
    left_ones += ones[t]
    right_size = total_size - left_size
    right_ones = total_ones - left_ones

    if right_size < k or left_size < k:
        continue

    p_left = Fraction(left_ones, left_size)
    p_right = Fraction(right_ones, right_size)
    score = min(p_left * (1 - p_left), p_right * (1 - p_right))

    if score > best_score:
        best_score = score
        # Найдено лучшее значение: прежние участки больше не подходят.
        sections.clear()

    # Отдельный if сохраняет и новый максимум, и участки с равной оценкой.
    if score == best_score:
        # До следующего прибытия состав смен не меняется.
        sections.append((t, next_date - 1))

    # На больших данных не печатаем тысячи промежуточных строк.
    if len(dates) <= 20:
        print("Отладка: участок", (t, next_date - 1), "оценка", score,
              "лучшая пока", best_score)

# Теперь в sections только лучшие участки, уже в порядке дат.
merged_sections = []
for sec_left, sec_right in sections:
    if len(merged_sections) > 0 and sec_left - merged_sections[-1][1] == 1:
        # Между участками нет пропущенного дня: продлеваем последний.
        curr_t_left, curr_t_right = merged_sections[-1]
        merged_sections[-1] = (curr_t_left, sec_right)
    else:
        merged_sections.append((sec_left, sec_right))

if len(dates) <= 20:
    print("Отладка: лучшие участки", sections)
    print("Отладка: после объединения", merged_sections)

if len(merged_sections) <= 0:
    print("NO")
else:
    print(len(merged_sections))
    for sec_left, sec_right in merged_sections:
        print(sec_left, sec_right)
