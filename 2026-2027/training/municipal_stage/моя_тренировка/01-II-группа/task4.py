from pathlib import Path
import pandas as pd

df = pd.read_csv(Path(__file__).with_name("ts6_raw.csv"), encoding="utf-8")

s = df["power"]
diff_t = s.diff()
ma_8_t = s.rolling(window=8, min_periods=8).mean()
ma_4_diff = diff_t.rolling(window=4, min_periods=4).mean()

median = float(s.median())

t = df["t"]
good_hours = (t % 96 >= 36) & (t % 96 <= 84)
answer = ((ma_4_diff >= 3) & (ma_8_t >= median) & good_hours).sum()

print(answer)
