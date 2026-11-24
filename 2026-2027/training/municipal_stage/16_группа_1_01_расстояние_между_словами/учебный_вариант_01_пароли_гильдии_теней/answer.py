alphabet = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"


def one_step(word: str) -> set:
    result = set()

    # 1. удалить одну любую букву
    for i in range(len(word)):
        result.add(word[:i] + word[i + 1 :])

        # 3. Заменить одну букву на другую русскую букву
        for letter in alphabet:
            if letter != word[i]:
                result.add(word[:i] + letter + word[i + 1 :])

    # 2. Вставить любую русскую букву в любое место, включая начало и конец строки
    for i in range(len(word) + 1):
        for letter in alphabet:
            result.add(word[:i] + letter + word[i:])

    return result


def two_steps(word: str) -> set:
    fisrt = one_step(word)
    second = set()

    for middle in fisrt:
        for candidate in one_step(middle):
            second.add(candidate)

    result = second - fisrt - {word}

    return result


word_1 = "СТУК"
word_2 = "КУСТЫ"
word_3 = "СТЫ"

near_1 = two_steps(word_1)
near_2 = two_steps(word_2)
near_3 = two_steps(word_3)

common_1 = (near_1 & near_2) - near_3
common_2 = (near_1 & near_3) - near_2
common_3 = (near_2 & near_3) - near_1
print(len(common_1), len(common_2), len(common_3))
