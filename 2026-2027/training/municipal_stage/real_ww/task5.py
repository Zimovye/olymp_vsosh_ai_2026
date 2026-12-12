# from pathlib import Path
# import pandas as pd
#
# df = pd.read_csv(Path(__file__).with_name("test.csv"), encoding="utf-8")
#
# df["weights"] = df["weights"].clip(0, 100)
#
# weights = []
# for w in df["weights"]:
# weights.append(w)
#
# weights.sort()

weights = [10, 20, 30, 40]
n = len(weights)
Q1 = 0.25 * (n + 1)
Q3 = 0.75 * (n + 1)
weights = [0] + weights

print(Q1, Q3)
if int(Q1) != Q1:
    diff = 1 - abs(int(Q1) - Q1)
    prev = int(abs(Q1 - abs(int(Q1) - Q1)))
    next = int(abs(Q1 + diff))
    Q1 = weights[prev] + diff * (weights[next] - weights[prev])
    print(diff, prev, next)
    print(Q1)
if int(Q3) != Q3:
    diff = 1 - abs(int(Q3) - Q3)
    prev = int(abs(Q3 - abs(int(Q3) - Q3)))
    next = int(abs(Q3 + diff))
    Q3 = weights[prev] + diff * (weights[next] - weights[prev])
    print(Q3)
