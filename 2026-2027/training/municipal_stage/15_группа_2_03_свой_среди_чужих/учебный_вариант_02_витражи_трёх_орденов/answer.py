from collections import Counter
from fractions import Fraction

# Ты мог обозначать цвета классами (0, 1, 2...)
points = [
    (0, 0, "blue"),
    (0, 4, "blue"),
    (4, 0, "blue"),
    (15, 4, "blue"),
    (9, 8, "orange"),
    (9, 12, "orange"),
    (13, 8, "orange"),
    (13, 12, "orange"),
    (1, 10, "green"),
    (6, 6, "green"),
    (10, 1, "green"),
    (15, 0, "green"),
]
test_points = [(2, 2), (3, 7), (11, 5), (13, 6)]

color_to_code = {"blue": 0, "orange": 1, "green": 2}
points = [(x, y, color_to_code[color]) for x, y, color in points]


def color_for_t(t, X: int, Y: int):
    distances = []
    for x, y, color in points:
        dist = t * (x - X) ** 2 + (y - Y) ** 2
        distances.append((dist, x, y, color))

    distances.sort()

    colors = Counter()
    for _, _, _, color in distances[:3]:
        colors[color] += 1

    m = max(colors.values())
    C = [(dist, x, y, color) for dist, x, y, color in distances if colors[color] == m]
    C = sorted(C)

    return C[0][3]


def find_border(X: int, Y: int):
    base_color = color_for_t(Fraction(1), X, Y)

    coefficients = []
    for x, y, _ in points:
        a = (x - X) ** 2
        b = (y - Y) ** 2
        coefficients.append((a, b))

    candidates = {Fraction(0), Fraction(1)}
    for i in range(len(coefficients)):
        for j in range(i + 1, len(coefficients)):
            a1, b1 = coefficients[i]
            a2, b2 = coefficients[j]
            if a1 == a2:
                continue

            candidate = Fraction(b2 - b1, a1 - a2)
            if 0 < candidate < 1:
                candidates.add(candidate)

    candidates = sorted(candidates)

    border = -1
    border_color = ""
    for curr_candidate, next_candidate in zip(candidates, candidates[1:]):
        middle = (curr_candidate + next_candidate) / 2

        curr_color = color_for_t(next_candidate, X, Y)
        if color_for_t(middle, X, Y) != base_color:
            border = next_candidate
            if curr_color == 0:
                border_color = "blue"
            elif curr_color == 1:
                border_color = "orange"
            else:
                border_color = "green"

    return border, border_color


for x, y in test_points:
    answer = find_border(x, y)
    if answer[0] == -1:
        print(-1)
    else:
        print(answer[0], answer[1])
