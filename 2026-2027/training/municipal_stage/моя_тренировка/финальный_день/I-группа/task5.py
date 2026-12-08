n = int(input())

objects = []
for _ in range(n):
    num = int(input())
    bits = format(num, "010b")
    objects.append(bits)

answer = 0
for feature in range(10):
    first = objects[0][feature]

    is_change = False
    for bits in objects:
        if bits[feature] != first:
            is_change = True
            break

    if is_change:
        answer += 1

print(answer)
