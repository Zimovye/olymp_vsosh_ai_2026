from collections import Counter
from fractions import Fraction

n = int(input())
sizes = Counter()
ones = Counter()

for _ in range(n):
    x, y = map(int, input().split())
    sizes[x] += 1
    ones[x] += y

total_ones = sum(ones.values())
left_size = 0
left_ones = 0

# Любая допустимая оценка неотрицательна: первый порог обязательно улучшит -1.
best_t = 0
best_score = Fraction(-1)
show_steps = n <= 10

for t in sorted(sizes):
    # Все объекты с одинаковым x должны оказаться в одной группе.
    left_size += sizes[t]
    left_ones += ones[t]
    right_size = n - left_size
    right_ones = total_ones - left_ones

    if right_size == 0:
        if show_steps:
            print("Порог:", t, "— справа пусто, такой порог не рассматриваем.")
        break

    p_left = Fraction(left_ones, left_size)
    p_right = Fraction(right_ones, right_size)
    score = (
        Fraction(left_size, n) * p_left * (1 - p_left)
        + Fraction(right_size, n) * p_right * (1 - p_right)
    )

    if show_steps:
        print("Порог:", t)
        print("Слева объектов:", left_size, "единиц:", left_ones)
        print("Справа объектов:", right_size, "единиц:", right_ones)
        print("Доли единиц:", p_left, p_right, "Общая оценка:", score)

    # Пороги идут по возрастанию: при равенстве сохраняем уже выбранный меньший.
    if score > best_score:
        best_score = score
        best_t = t

if best_score < 0:
    # В PDF ответ для всех одинаковых x не определён; это учебная диагностика.
    print("Нет допустимого разбиения: все значения x одинаковы.")
else:
    print(best_t)
