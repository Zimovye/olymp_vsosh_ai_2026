alphabet = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"


def step_one(word: str) -> set:
    result = set()
    n = len(word)

    for i in range(n):
        result.add(word[:i] + word[i + 1 :])

        for letter in alphabet:
            if letter != word[i]:
                result.add(word[:i] + letter + word[i + 1 :])

    for i in range(n + 1):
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


word1 = "СТУК"
word2 = "КУСТЫ"

near1 = step_two(word1)
near2 = step_two(word2)

answer = len(near1 & near2)
print(answer)
