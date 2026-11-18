# Учебный пример к группе II, № 6 «Распознавание объектов».
n, m = map(int, input().split())
boxes = {}

for i in range(n):
    row = list(map(int, input().split()))

    for j, color in enumerate(row):
        # Фон может оказаться внутри рамки, но своей рамки у него нет.
        if color == 0:
            continue

        if color not in boxes:
            # Первая клетка пока задаёт все четыре границы рамки.
            boxes[color] = (i, i, j, j)
        else:
            top, bottom, left, right = boxes[color]
            boxes[color] = (
                min(top, i),
                max(bottom, i),
                min(left, j),
                max(right, j),
            )

answer = 0
for color, (top, bottom, left, right) in boxes.items():
    # Обе крайние строки и оба крайних столбца входят в прямоугольник.
    height = bottom - top + 1
    width = right - left + 1
    area = height * width
    answer += area

print(answer)
