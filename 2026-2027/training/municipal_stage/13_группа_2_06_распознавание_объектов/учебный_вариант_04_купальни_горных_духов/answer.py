n, m, k = map(int, input().split())
r1, c1, r2, c2 = map(int, input().split())
u1, v1, u2, v2 = map(int, input().split())

box = {}
for i in range(n):
    row = list(map(int, input().split()))
    for j, color in enumerate(row):
        if color == 0:
            continue
        if color not in box:
            box[color] = (i, i, j, j)
        else:
            top, bottom, left, right = box[color]
            box[color] = (
                min(top, i),
                max(bottom, i),
                min(left, j),
                max(right, j),
            )

answer = 0
for top, bottom, left, right in box.values():
    # Расширяем границы
    top = max(0, top - k)
    bottom = min(n - 1, bottom + k)
    left = max(0, left - k)
    right = min(m - 1, right + k)

    # Ограничаваем только оплачиваемой территорией
    top_def, bottom_def, left_def, right_def = r1 - 1, r2 - 1, c1 - 1, c2 - 1
    top = max(top, top_def)
    bottom = min(bottom, bottom_def)
    left = max(left, left_def)
    right = min(right, right_def)

    # Смотрю, сколько купель отнимает угольков конкретно у этой артели
    font_top = max(top, u1 - 1)
    font_bottom = min(bottom, u2 - 1)
    font_left = max(left, v1 - 1)
    font_right = min(right, v2 - 1)

    area = (max(0, bottom - top + 1)) * (max(0, right - left + 1))
    font_area = (max(0, font_bottom - font_top + 1)) * (
        max(0, font_right - font_left + 1)
    )

    answer += area - font_area
print(answer)
