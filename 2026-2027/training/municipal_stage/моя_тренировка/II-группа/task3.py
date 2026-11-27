from fractions import Fraction

points = [
    (0, 0, 0),
    (0, 3, 0),
    (3, 0, 0),
    (3, 3, 0),
    (8, 8, 1),
    (8, 11, 1),
    (11, 8, 1),
    (11, 11, 1),
]
test_points = [(5, 2), (7, 5), (4, 6)]


def color_for_t(t, X: int, Y: int) -> int:
    distances = []
    for x, y, color in points:
        dist = t * (x - X) ** 2 + (y - Y) ** 2
        distances.append((dist, x, y, color))

    distances.sort()

    blue = 0
    for _, _, _, color in distances[:3]:
        if color == 0:
            blue += 1

    if blue >= 2:
        return 0
    else:
        return 1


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
    for curr_candidate, next_candidate in zip(candidates, candidates[1:]):
        middle = (curr_candidate + next_candidate) / 2

        if color_for_t(middle, X, Y) != base_color:
            border = next_candidate
        if color_for_t(next_candidate, X, Y) != base_color:
            border = next_candidate

    return border


for x, y in test_points:
    print(find_border(x, y))
