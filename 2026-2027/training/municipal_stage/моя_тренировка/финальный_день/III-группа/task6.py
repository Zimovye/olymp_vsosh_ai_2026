def find_rectangle(board: list[list[int]], k: int):
    n, m = len(board), len(board[0])

    best_area = n * m
    answer = (1, 1, n, m)

    for top in range(n):
        if best_area == k:
            break

        columns = [set() for _ in range(m)]
        band_colors = set()

        for bottom in range(top, n):
            height = bottom - top + 1

            if height >= best_area:
                break

            changed = False
            for j in range(m):
                color = board[bottom][j]
                if color not in columns[j]:
                    columns[j].add(color)
                    band_colors.add(color)
                    changed = True

            if not changed:
                continue
            if len(band_colors) < k:
                continue

            min_width = (k + height - 1) // height
            if min_width * height >= best_area:
                continue

            last = {color: 0 for color in range(1, k + 1)}
            for right in range(1, m + 1):
                for color in columns[right - 1]:
                    last[color] = right

                left = min(last.values())
                if left == 0:
                    continue

                width = right - left + 1
                area = height * width
                if area < best_area:
                    best_area = area
                    answer = (top + 1, left, bottom + 1, right)

    return answer, best_area


n, m, k = map(int, input().split())
board = []
for _ in range(n):
    board.append(list(map(int, input().split())))
answer, best_area = find_rectangle(board, k)

print(
    answer[0],
    answer[1],
    answer[2],
    answer[3],
)
