alphabet = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"


def step_one(word: str) -> set:
    result = set()

    for i in range(len(word)):
        result.add(word[:i] + word[i + 1 :])

        for letter in alphabet:
            if letter != word[i]:
                result.add(word[:i] + letter + word[i + 1 :])

    for i in range(len(word) + 1):
        for letter in alphabet:
            result.add(word[:i] + letter + word[i:])

    return result


def step_two(word: str) -> set:
    first = step_one(word)
    second = set()

    for middle in first:
        for candidate in step_one(middle):
            second.add(candidate)

    result = second - first - {word}

    return result


word_1 = "СТУК"
word_2 = "КУСТЫ"
word_3 = "СТЫ"

near_1 = step_two(word_1)
near_2 = step_two(word_2)
near_3 = step_two(word_3)

common_1 = near_1 & near_2 - near_3
common_2 = near_1 & near_3 - near_2
common_3 = near_2 & near_3 - near_1

minlen_1 = len(min(common_1, key=len))
amount_minlen_1 = sum(len(candidate) == minlen_1 for candidate in common_1)

minlen_2 = len(min(common_2, key=len))
amount_minlen_2 = sum(len(candidate) == minlen_2 for candidate in common_2)

minlen_3 = len(min(common_3, key=len))
amount_minlen_3 = sum(len(candidate) == minlen_3 for candidate in common_3)

print(len(common_1), minlen_1, amount_minlen_1)
print(len(common_2), minlen_2, amount_minlen_2)
print(len(common_3), minlen_3, amount_minlen_3)
