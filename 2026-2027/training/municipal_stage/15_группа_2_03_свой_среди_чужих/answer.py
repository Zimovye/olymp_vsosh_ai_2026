from fractions import Fraction

points = [
    (0, 0, "blue"),
    (0, 3, "blue"),
    (3, 0, "blue"),
    (3, 3, "blue"),
    (8, 8, "orange"),
    (8, 11, "orange"),
    (11, 8, "orange"),
    (11, 11, "orange"),
]
test_points = [(5, 2), (4, 6), (7, 5)]


def make_pred(t, X: int, Y: int) -> str:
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
    base_color = make_pred(Fraction(1), X, Y)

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
                # Мы это пропускаем, чтобы избежать ошибки ZeroDivisionError?
                continue
            candidate = Fraction(b2 - b1, a1 - a2)
            # Если он будет равен 1 то возможен конфликт с base_color?
            if 0 <= candidate < 1:
                candidates.add(candidate)

    # Почему не `candidates.sort()`? Что будет, если мы не будем сортировать?
    candidates = sorted(candidates)

    border = -1
    for curr_candidate, next_candidate in zip(candidates, candidates[1:]):
        middle = (curr_candidate + next_candidate) / 2
        if make_pred(middle, X, Y) != base_color:
            # Поясни момент подробнее, я не понял. А что если ещё может подойти t, который между middle и next_candidate?
            border = next_candidate
        if make_pred(next_candidate, X, Y) != base_color:
            border = next_candidate

    return border


answers = []
for x, y in test_points:
    answers.append(find_border(x, y))

print(", ".join(map(str, answers)))
