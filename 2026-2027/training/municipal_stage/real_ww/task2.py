from itertools import permutations

nums1 = [1, 1, 1, 1, 1]
nums2 = [7, 7, 7, 7, 7]
nums3 = [7, 7, 7, 7, 1]
nums4 = [7, 7, 7, 1, 1]
nums5 = [7, 7, 1, 1, 1]
nums6 = [7, 1, 1, 1, 1]


all_vars = []
all_vars = all_vars + list(permutations(nums1))
all_vars = all_vars + list(permutations(nums2))
all_vars = all_vars + list(permutations(nums3))
all_vars = all_vars + list(permutations(nums4))
all_vars = all_vars + list(permutations(nums5))
all_vars = all_vars + list(permutations(nums6))
all_vars = set(all_vars)

answer = 0
for left in all_vars:
    sum_left = sum(left)
    for right in all_vars:
        sum_right = sum(right)
        if sum_left == sum_right:
            answer += 1
print(answer)
