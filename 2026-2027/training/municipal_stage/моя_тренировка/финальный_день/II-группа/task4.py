from pathlib import Path
import pandas as pd

df = pd.read_csv(Path(__file__).with_name("ts6_raw.csv"), encoding="utf-8")

x_t = df["power"]

d_t = x_t.diff()
ma_8 = x_t.rolling(window=8, min_periods=8).mean()
ma_diff_4 = d_t.rolling(window=4, min_periods=4).mean()
med = x_t.median()

t = df["t"]
good_hours = (t % 96 >= 36) & (t % 96 <= 84)

count = (ma_diff_4 >= 3) & (ma_8 >= med) & good_hours

answer = count.sum()
print(answer)
