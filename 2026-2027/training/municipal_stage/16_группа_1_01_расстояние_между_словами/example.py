alphabet = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"


def one_step(word):
    result = set()

    for i in range(len(word)):
        # Соединяем части до и после буквы, чтобы удалить именно её.
        result.add(word[:i] + word[i + 1:])

        for letter in alphabet:
            # Замена буквы на саму себя не была бы одним действием из условия.
            if letter != word[i]:
                result.add(word[:i] + letter + word[i + 1:])

    # Мест для вставки на одно больше, чем букв: можно вставить и в конец.
    for i in range(len(word) + 1):
        for letter in alphabet:
            result.add(word[:i] + letter + word[i:])

    return result


def two_steps(word):
    first = one_step(word)
    second = set()

    for middle in first:
        for candidate in one_step(middle):
            second.add(candidate)

    # После двух действий могли получиться строки, доступные и более коротким путём.
    result = second - first - {word}

    print("Исходное слово:", word)
    print("На расстоянии 1:", len(first))
    print("Получено после двух действий:", len(second))
    print("На расстоянии ровно 2:", len(result))
    return result


# Учебная пара. В исходной задаче здесь будут «СТУК» и «КУСТЫ».
word_1 = "КОТ"
word_2 = "САДЫ"

near_1 = two_steps(word_1)
near_2 = two_steps(word_2)

# & оставляет строки, которые есть в обоих множествах.
common = sorted(near_1 & near_2)
print("Общие строки (первые 10):", common[:10])
print("Количество:", len(common))
