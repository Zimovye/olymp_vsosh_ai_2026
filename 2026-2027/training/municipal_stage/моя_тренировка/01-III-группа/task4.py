from pathlib import Path
import pandas as pd
import numpy as np

df = pd.read_csv(Path(__file__).with_name("group_by.csv"), encoding="utf-8")

df["score"] = df["score"].replace("", np.nan)
df["score"] = df["score"].fillna(0)
df["score"] = df["score"].clip(0, 100)

good = (~df["cheat_flag"]) & (df["attempt_no"] == 1)
df = df[good].copy()

mean_pupil_score = df.groupby("student_id")["score"].mean()
good = (mean_pupil_score >= 60) & (mean_pupil_score < 80)

print(good.sum())
