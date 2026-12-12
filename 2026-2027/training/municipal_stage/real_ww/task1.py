from itertools import permutations

nums1 = [0, 0, 0, 0]
nums2 = [1, 1, 1, 1]
nums3 = [0, 1, 1, 1]
nums4 = [0, 0, 1, 1]
nums5 = [0, 0, 0, 1]

all_vars = []
all_vars = all_vars + list(permutations(nums1))
all_vars = all_vars + list(permutations(nums2))
all_vars = all_vars + list(permutations(nums3))
all_vars = all_vars + list(permutations(nums4))
all_vars = all_vars + list(permutations(nums5))
all_vars = set(all_vars)

answer = 0
for var in all_vars:
    p, q, r, s = var
    u, v, w, x = var
    new_p = p * u + q * w
    new_q = p * v + q * x
    new_r = r * u + s * w
    new_s = r * v + s * x
    if new_p == new_q == new_r == new_s == 0:
        answer += 1
print(answer)
