from fractions import Fraction

points = [
    (0, 0, "blue"),
    (0, 4, "blue"),
    (4, 0, "blue"),
    (15, 4, "blue"),
    (9, 8, "orange"),
    (9, 12, "orange"),
    (13, 8, "orange"),
    (13, 12, "orange"),
]
test_points = [(2, 3), (8, 4), (9, 5)]


def color_for_t(t, X: int, Y: int) -> str:
    distances = []
    for x, y, color in points:
        dist = t * (x - X) ** 2 + (y - Y) ** 2
        distances.append((dist, x, y, color))

    distances.sort()

    blue = 0
    for _, _, _, color in distances[:3]:
        if color == "blue":
            blue += 1

    if blue >= 2:
        return "blue"
    else:
        return "orange"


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
    color_for_border = ""
    for curr_candidate, next_candidate in zip(candidates, candidates[1:]):
        middle = (curr_candidate + next_candidate) / 2

        curr_color = color_for_t(middle, X, Y)
        if curr_color != base_color:
            border = next_candidate
            # На границе цвет может отличаться от цвета внутри промежутка.
            color_for_border = color_for_t(border, X, Y)

    return border, color_for_border


answers = []
for x, y in test_points:
    answers.append(find_border(x, y))

for answer in answers:
    if answer[0] == -1:
        print(-1)
    else:
        print(answer[0], answer[1])
