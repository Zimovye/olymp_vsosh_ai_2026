# Готовый пример к задаче «Тепловая карта».
# Для первого запуска скопируй ввод из УСЛОВИЕ.md.


def find_rectangle(board, k, debug=False):
    n = len(board)
    m = len(board[0])
    # По условию на всей карте есть все цвета: это уже допустимый ответ.
    best_area = n * m
    answer = (1, 1, n, m)

    for top in range(n):
        # Для k разных цветов нужны хотя бы k клеток. Меньше уже не получится.
        if best_area == k:
            break

        # У каждого столбца своё множество цветов внутри выбранных строк.
        columns = [set() for _ in range(m)]
        band_colors = set()

        for bottom in range(top, n):
            height = bottom - top + 1
            # Даже ширина 1 при такой высоте уже не улучшит ответ.
            if height >= best_area:
                break

            changed = False
            for j in range(m):
                color = board[bottom][j]
                if color not in columns[j]:
                    columns[j].add(color)
                    band_colors.add(color)
                    changed = True

            if debug:
                print("\nСтроки:", top + 1, "—", bottom + 1)
                print("Цвета по столбцам:", [sorted(colors) for colors in columns])

            # Без нового цвета в столбцах большая высота не даст меньшую площадь.
            if not changed:
                continue
            # Если цвета нет во всей полосе, выбор столбцов его тоже не добавит.
            if len(band_colors) < k:
                if debug:
                    print("В этих строках пока не хватает цветов.")
                continue

            # В столбце height клеток: для k цветов нужно хотя бы столько столбцов.
            min_width = (k + height - 1) // height
            if height * min_width >= best_area:
                continue

            # Номера столбцов здесь с 1; ноль означает «цвет ещё не встречался».
            last = {color: 0 for color in range(1, k + 1)}
            for right in range(1, m + 1):
                for color in columns[right - 1]:
                    last[color] = right

                # Начав правее этого столбца, потеряем хотя бы один цвет.
                left = min(last.values())
                if debug:
                    print("Правый столбец:", right, "последние появления цветов:", last)

                if left == 0:
                    continue

                width = right - left + 1
                area = height * width
                if area < best_area:
                    best_area = area
                    answer = (top + 1, left, bottom + 1, right)
                    if debug:
                        print("Новый лучший прямоугольник:", answer, "площадь:", area)

    return answer, best_area


n, m, k = map(int, input().split())
board = []
for _ in range(n):
    board.append(list(map(int, input().split())))

debug = n * m <= 16
answer, best_area = find_rectangle(board, k, debug)

if debug:
    print("\nМинимальная площадь:", best_area)
    print("Ответ — верхняя строка, левый столбец, нижняя строка, правый столбец:")
print(answer[0], answer[1], answer[2], answer[3])
