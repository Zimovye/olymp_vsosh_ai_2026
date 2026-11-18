from collections import Counter

n, m = map(int, input().split())

boxes = {}
cnt_colors = Counter()
for i in range(n):
    row = list(map(int, input().split()))
    for j, color in enumerate(row):
        if color == 0:
            continue
        cnt_colors[color] += 1

        # Как это сделать динамично, так как это программная задача важно вписаться в ограничения, и мой способ возможно не впишеться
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

# номер выбранной дружины и количество клеток её рамки, в которых нет её шатров
best_color = (0, 0)
for color, (top, bottom, left, right) in boxes.items():
    height = bottom - top + 1
    width = right - left + 1
    area = (
        height * width - cnt_colors[color]
    )  # количество клеток её рамки, в которых нет её шатров

    # Номер 0 означает, что реальная дружина ещё не выбрана.
    if (
        best_color[0] == 0
        or area > best_color[1]
        or (area == best_color[1] and color < best_color[0])
    ):
        best_color = (color, area)
print(best_color[0], best_color[1])
