n, m = map(int, input().split())

boxes = {}

for i in range(n):
    row = map(int, input().split())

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
for top, bottom, left, right in boxes.values():
    height = bottom - top + 1
    width = right - left + 1
    area = height * width
    answer += area

print(answer)
