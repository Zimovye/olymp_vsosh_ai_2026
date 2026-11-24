alphabet = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"


def one_step(word: str) -> set:
    result = set()

    # 1. Убрать из слова одну любую букву
    for i in range(len(word)):
        result.add(word[:i] + word[i + 1 :])

        # 3. Заменить любую букву в слове на любую другую букву
        for letter in alphabet:
            if letter != word[i]:
                result.add(word[:i] + letter + word[i + 1 :])

    # 2. Добавить в любое место слова любую букву
    for i in range(len(word) + 1):
        for letter in alphabet:
            # Почему код не ломается и мне не приходится делать так, как я ниже сделал (закоментировал)
            result.add(word[:i] + letter + word[i:])

            # result.add(word[:min(i, len(word))] + letter + word[min(i, len(word)):])

    return result


def two_step(word: str):
    first = one_step(word)
    second = set()

    for middle in first:
        for candidate in one_step(middle):
            second.add(candidate)

    # Объясни ещё раз эту строчку
    result = second - first - {word}

    return result


word_1 = "КУСТЫ"
word_2 = "СТУК"

near_1 = two_step(word_1)
near_2 = two_step(word_2)

common = near_1 & near_2
print(len(common))
