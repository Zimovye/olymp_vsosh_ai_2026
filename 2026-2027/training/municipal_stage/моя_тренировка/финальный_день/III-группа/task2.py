from itertools import permutations

nums = [-4, -5, 20, 25]
all_vars = permutations(nums)

traces_ab = []
traces_ba = []
u, v, w, x = -1, 4, 5, 10
for var in all_vars:
    p, q, r, s = var

    new_p = p * u + q * w
    new_s = r * v + s * x
    trace_ab = new_p + new_s
    traces_ab.append(trace_ab)

    new_p = u * p + v * r
    new_s = w * q + x * s
    trace_ba = new_p + new_s
    traces_ba.append(trace_ba)

print(max(traces_ab))
print(max(traces_ba))
