from itertools import permutations

p, q, r, s = -1, 4, 5, 10
nums = [-4, -5, 20, 25]
all_vars = permutations(nums)

traces_ab = []
traces_ba = []
for var in all_vars:
    u, v, w, x = var

    trace_ab = (p * u + q * w) + (r * v + s * x)
    traces_ab.append(trace_ab)

    trace_ba = (u * p + v * r) + (w * q + x * s)
    traces_ba.append(trace_ba)

print(max(traces_ab))
print(max(traces_ba))
