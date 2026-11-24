from collections import Counter
from fractions import Fraction

points = [
    (0, 0, 0, 1),
    (0, 4, 0, 2),
    (4, 0, 0, 1),
    (15, 4, 0, 3),
    (9, 8, 1, 2),
    (9, 12, 1, 1),
    (13, 8, 1, 3),
    (13, 12, 1, 1),
    (1, 10, 2, 3),
    (6, 6, 2, 1),
    (10, 1, 2, 2),
    (15, 0, 2, 1),
]
test_points = [(14, 3), (1, 7), (5, 5), (6, 10)]
code_to_color = {0: "blue", 1: "orange", 2: "green"}


def color_for_t(t, X: int, Y: int) -> int:
    distances = []
    for x, y, color, weight in points:
        dist = t * (x - X) ** 2 + (y - Y) ** 2
        distances.append((dist, x, y, color, weight))

    distances.sort()

    votes = Counter()
    for _, _, _, color, weight in distances[:3]:
        votes[color] += weight

    m = max(votes.values())
    C = [(dist, x, y, color) for dist, x, y, color, _ in distances if votes[color] == m]
    C.sort()

    return C[0][3]


def find_border(X: int, Y: int):
    base_color = color_for_t(Fraction(1), X, Y)

    coefficients = []
    for x, y, _, _ in points:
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
    color_for_border = -1
    for curr_candidate, next_candidate in zip(candidates, candidates[1:]):
        middle = (curr_candidate + next_candidate) / 2

        if color_for_t(middle, X, Y) != base_color:
            border = next_candidate
            color_for_border = color_for_t(border, X, Y)

    return border, color_for_border


for x, y in test_points:
    answer = find_border(x, y)
    if answer[0] == -1:
        print(-1)
    else:
        print(answer[0], code_to_color[answer[1]])
