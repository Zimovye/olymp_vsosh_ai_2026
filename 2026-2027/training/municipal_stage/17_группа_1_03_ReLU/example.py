# Готовый учебный пример: пять слагаемых вместо 2025.
from fractions import Fraction

c = -1
thresholds = [0, 3, 4, 7, 8]
weights = [1, -1, -1, 1, 1]


def relu_sum(x):
    """Вычисляет F(x) для выбранных выше порогов, знаков и константы."""
    value = c
    for t, w in zip(thresholds, weights):
        # До порога вклад равен нулю; после порога знак вклада задаёт w.
        value += w * max(0, x - t)
    return value


print("Как работает ReLU:")
for z in [-2, 0, 3]:
    print("ReLU(", z, ") =", max(0, z))

print("\nСлева от первого порога F(x) =", c, "— корней нет.")

slope = 0
roots = []
for i, left in enumerate(thresholds):
    # При включении очередного слагаемого наклон меняется на его вес: +1 или -1.
    slope += weights[i]
    value_at_left = relu_sum(left)
    if i + 1 < len(thresholds):
        print("\nУчасток от", left, "до", thresholds[i + 1])
    else:
        print("\nУчасток от", left, "вправо без конца")
    print("F в начале участка:", value_at_left, "; наклон:", slope)

    if slope == 0:
        # В выбранном примере постоянное значение ненулевое.
        print("Горизонтальный участок, корней нет.")
        continue

    # От начала участка значение меняется как F(left) + slope * (x - left).
    # Приравниваем это выражение к нулю, не округляя найденный x.
    root = Fraction(left) - Fraction(value_at_left, slope)
    if root < left:
        continue
    if i + 1 < len(thresholds) and root >= thresholds[i + 1]:
        continue
    roots.append(root)
    print("Корень на этом участке:", root)

print("\nКорни учебного примера:", ", ".join(map(str, roots)))
print("Количество различных корней:", len(roots))

# Теперь вычислим верхнюю границу кодом, без готовой формулы.
# Наклоны — целые числа: каждое новое слагаемое прибавляет +1 или -1.
# Пока наклон ненулевой и не достигает нуля, его знак сохраняется.
# На таком участке функция может пройти через ноль не больше одного раза.
n = 2025

# best[наклон] — наибольшее число начавшихся наклонных участков
# среди рассмотренных вариантов знаков, заканчивающихся этим наклоном.
# Один такой участок может включать несколько прямых отрезков:
# до горизонтальной паузы знак наклона остаётся одним и тем же.
best = {0: 0}
print("\nСлагаемых -> верхняя граница числа корней:")
for step in range(1, n + 1):
    next_best = {}
    for old_slope, sections in best.items():
        for w in [-1, 1]:
            new_slope = old_slope + w
            new_sections = sections
            if old_slope == 0:
                # После горизонтального участка начинается новый наклонный.
                new_sections += 1
            if new_sections > next_best.get(new_slope, -1):
                # При одном наклоне дальнейшие возможности одинаковы:
                # сохраняем вариант с большим числом уже начатых участков.
                next_best[new_slope] = new_sections
    best = next_best
    if step <= 7 or step == n:
        print(step, "->", max(best.values()))
    if step <= 3:
        print("  Наклон -> лучшее число участков:", best)

upper_bound = max(best.values())
print("Верхняя граница:", upper_bound)

# Количество наклонных участков — пока лишь верхняя граница числа корней.
# Проверим достижимость: построим настоящую функцию и посчитаем её корни.
# Здесь допустимый выбор другой: пороги 1, 2, ..., n и c = -1/2.
large_thresholds = list(range(1, n + 1))
pattern = [1, -1, -1, 1]
large_weights = []
for i in range(n):
    large_weights.append(pattern[i % len(pattern)])
large_c = Fraction(-1, 2)

print("\nСтроим функцию с", n, "слагаемыми:")
print("Первые пороги:", large_thresholds[:8])
print("Первые веса:", large_weights[:8])
print("c =", large_c)

large_roots = []
large_slope = 0
large_value = large_c
zero_interval = large_c == 0
for i, left in enumerate(large_thresholds):
    large_slope += large_weights[i]
    if large_slope == 0:
        if large_value == 0:
            zero_interval = True
    else:
        root = Fraction(left) - Fraction(large_value, large_slope)
        if root >= left:
            if i + 1 == n or root < large_thresholds[i + 1]:
                large_roots.append(root)

    if i + 1 < n:
        # По прямому участку доходим до следующего порога:
        # изменение значения = наклон * длина участка.
        width = large_thresholds[i + 1] - left
        large_value += large_slope * width

print("Первые корни:", ", ".join(map(str, large_roots[:3])))
print("Последние корни:", ", ".join(map(str, large_roots[-3:])))
print("Число найденных корней:", len(large_roots))
print("Есть целый нулевой участок:", zero_interval)
if not zero_interval and len(large_roots) == upper_bound:
    print("Верхняя граница достигнута. Значит, максимум:", len(large_roots))

