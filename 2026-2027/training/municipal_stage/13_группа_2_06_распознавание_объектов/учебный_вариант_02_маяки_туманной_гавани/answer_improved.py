n, m, k = map(int, input().split())
boxes = {}

for i in range(n):
    row = list(map(int, input().split()))
    for j, color in enumerate(row):
        if color == 0:
            continue

        if color not in boxes:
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
i = 0
for top, bottom, left, right in boxes.values():
    # Запас с каждой стороны не может превышать число клеток до края карты.
    height = bottom - top + 1 + min(k, top) + min(k, n - bottom - 1)
    width = right - left + 1 + min(k, left) + min(k, m - right - 1)

    # Показываем только первую рамку, чтобы вывод оставался коротким.
    if i == 0:
        print("Исходная рамка (верх, низ, лево, право):", (top, bottom, left, right))
        print("Добавили строк сверху:", min(k, top), "снизу:", min(k, n - bottom - 1))
        print("Добавили столбцов слева:", min(k, left), "справа:", min(k, m - right - 1))
        print("Высота защиты:", height, "Ширина защиты:", width)
        i = 1

    area = height * width
    answer += area
print(answer)
