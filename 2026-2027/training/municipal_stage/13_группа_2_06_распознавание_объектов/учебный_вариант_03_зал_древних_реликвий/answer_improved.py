n, m, k = map(int, input().split())
r1, c1, r2, c2 = map(int, input().split())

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

# Какой есть способ лучше?
answer = 0
# На больших таблицах не печатаем все рамки и промежуточные значения.
show_steps = n * m <= 20
if show_steps:
    print("Исходные рамки:", boxes)
for color, (top, bottom, left, right) in boxes.items():
    # Сначала считаю после прибавления k
    top = max(0, top - k)
    bottom = min(n - 1, bottom + k)
    left = max(0, left - k)
    right = min(m - 1, right + k)

    # Считаю п/у-льник охраняемой зоны
    top_def, bottom_def, left_def, right_def = r1 - 1, r2 - 1, c1 - 1, c2 - 1

    # Теперь ограничиваю зону династии, в соотвествии с охраняемой зоной
    # Общая область начинается позже и заканчивается раньше каждой из двух рамок.
    top = max(top, top_def)
    bottom = min(bottom, bottom_def)
    left = max(left, left_def)
    right = min(right, right_def)

    # Индекс 0 допустим; общих клеток нет, когда границы идут в обратном порядке.
    height = max(0, bottom - top + 1)
    width = max(0, right - left + 1)
    area = height * width
    if show_steps:
        print("Династия:", color, "Границы пересечения:", (top, bottom, left, right))
        print("Высота:", height, "Ширина:", width, "Площадь:", area)
    answer += area
print(answer)
