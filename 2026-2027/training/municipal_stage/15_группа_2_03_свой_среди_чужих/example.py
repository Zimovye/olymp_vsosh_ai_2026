# Учебный пример: четыре обучающие точки вместо восьми, одна тестовая.
from fractions import Fraction

points = [(0, 1, "синий"), (1, 1, "синий"),
          (2, 0, "оранжевый"), (3, 0, "оранжевый")]
test_x, test_y = 0, 0


def color_for_t(t, show=False):
    # t = lambda**2: считаем квадрат расстояния, чтобы не извлекать корень.
    distances = []
    for x, y, color in points:
        distance = t * (x - test_x) ** 2 + (y - test_y) ** 2
        distances.append((distance, x, y, color))

    # При равных расстояниях сравниваются x, затем y.
    # Поскольку lambda > 0, порядок x и lambda*x одинаковый.
    distances.sort()
    if show:
        print("\nt = lambda² =", t)
        for distance, x, y, color in distances:
            print(color, (x, y), "квадрат расстояния:", distance)

    blue = 0
    if show:
        print("Голосуют:")
    for distance, x, y, color in distances[:3]:
        if show:
            print(" ", color, (x, y))
        if color == "синий":
            blue += 1
    if blue >= 2:
        prediction = "синий"
    else:
        prediction = "оранжевый"
    if show:
        print("Предсказанный цвет:", prediction)
    return prediction


def find_border():
    base_color = color_for_t(Fraction(1), show=True)

    # Квадрат каждого расстояния имеет вид a*t + b.
    coefficients = []
    for x, y, color in points:
        a = (x - test_x) ** 2
        b = (y - test_y) ** 2
        coefficients.append((a, b))

    # По условию другой цвет возможен только до границы L <= 1.
    # Поэтому достаточно полностью проверить 0 < t <= 1, где t = lambda**2.
    borders = {Fraction(0), Fraction(1)}
    for i in range(len(coefficients)):
        for j in range(i + 1, len(coefficients)):
            a1, b1 = coefficients[i]
            a2, b2 = coefficients[j]
            if a1 == a2:
                # При равных наклонах порядок этой пары не меняется с t.
                continue
            candidate = Fraction(b2 - b1, a1 - a2)
            if 0 < candidate < 1:
                borders.add(candidate)
    borders = sorted(borders)

    print("\nКандидаты на границу:")
    for candidate in borders[1:]:
        print(candidate)

    answer = -1
    for left, right in zip(borders, borders[1:]):
        # Между соседними пересечениями порядок всех расстояний постоянен.
        middle = (left + right) / 2
        inside_color = color_for_t(middle)
        edge_color = color_for_t(right)
        print("\nИнтервал", left, "< t <", right, ":", inside_color)
        print("В точке t =", right, ":", edge_color)

        if inside_color != base_color:
            # Идём слева направо: сохраняем правый край участка с другим цветом.
            answer = right
        if edge_color != base_color:
            # Равные расстояния могут дать другой цвет и в самой границе.
            answer = right

    if answer == -1:
        print("\nИнтересных значений нет: цвет не меняется.")
    else:
        print("\nГраница t = L²:", answer)
        print("Цвет на границе:", color_for_t(answer))
    return answer


answer = find_border()
print("\nОтвет:", answer)
