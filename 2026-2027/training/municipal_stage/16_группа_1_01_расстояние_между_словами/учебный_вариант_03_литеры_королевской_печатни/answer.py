from collections import Counter

alphabet = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"


def one_step(word: str) -> set:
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

common_1 = near_1 & near_2 - near_3
common_2 = near_1 & near_3 - near_2
common_3 = near_2 & near_3 - near_1

for library in [common_1, common_2, common_3]:
    L = len(min(library, key=len))
    K = 0
    kit = Counter()
    for x in library:
        if len(x) == L:
            K += 1
        kit[tuple(sorted(x))] += 1  # Как можно лучше записать?
    M = max(kit.values())
    F = sum(v == M for v in kit.values())
    print(len(library), L, K, M, F)
