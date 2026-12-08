from pathlib import Path
import pandas as pd
import numpy as np

df = pd.read_csv(Path(__file__).with_name("group_by.csv"), encoding="utf-8")

df["score"] = df["score"].replace("", np.nan)
df["score"] = df["score"].fillna(0)

# mas_neg = df["score"] < 0
# df.loc[mas_neg, "score"] = 0
# mas_high = df["score"] > 100
# df.loc[mas_high, "score"] = 100

df["score"] = df["score"].replace("", np.nan)
df["score"] = df["score"].fillna(0)
df["score"] = df["score"].clip(0, 100)

good = (~df["cheat_flag"]) & (df["attempt_no"] == 1)
df = df[good].copy()

avg_score = df.groupby("student_id")["score"].mean()

answer = ((avg_score >= 60) & (avg_score < 80)).sum()
print(answer)
