from itertools import permutations

nums = [-4, -5, 20, 25]
all_vars = permutations(nums)
p, q, r, s = -1, 4, 5, 10

traces_ab = []
traces_ba = []
for var in all_vars:
    u, v, w, x = var

    trace_ab = (p * u + q * w) + (r * v + s * x)
    trace_ba = (u * p + v * r) + (w * q + x * s)

    traces_ab.append(trace_ab)
    traces_ba.append(trace_ba)

print(max(traces_ab))
print(max(traces_ba))
