from itertools import permutations

nums = [1, 2, 3, 6]
all_vars = permutations(nums)

answer = 0
for var in all_vars:
    p, q, r, s = var
    det = p * s - q * r
    if det > 0:
        answer += 1

print(answer)
