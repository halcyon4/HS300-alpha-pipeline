
from pathlib import Path

import pandas as pd
from src.api_clients import get_fred

# 1. 定位项目根目录
ROOT = Path(__file__).resolve().parents[1]

# 2. 初始化 FRED API
fred = get_fred()

print("FRED connection successful!")
print("Downloading ALFRED GDP vintage data...")

# 3. 获取 GDP 全部历史发布及修订记录
# 注意：这里不限制 realtime_start，
# 否则可能丢失 2020 年之前发布的初始版本。
df = fred.get_series_all_releases("GDP")

if df.empty:
    raise RuntimeError("ALFRED 没有返回数据")

# 4. 处理数据类型
df["date"] = pd.to_datetime(df["date"])
df["realtime_start"] = pd.to_datetime(df["realtime_start"])
df["value"] = pd.to_numeric(df["value"], errors="coerce")

df = df.sort_values(
    ["date", "realtime_start"]
).reset_index(drop=True)

# 5. 保存完整历史版本
raw_dir = ROOT / "data" / "raw"
raw_dir.mkdir(parents=True, exist_ok=True)

raw_path = raw_dir / "alfred_gdp_releases.parquet"
df.to_parquet(raw_path, index=False)

# 6. 构造历史时点快照
cutoff = pd.Timestamp("2021-06-30")

known = df[
    (df["realtime_start"] <= cutoff)
    & (df["value"].notna())
].copy()

# 每个 GDP 观测期只保留截止日之前最新的版本
pit = (
    known.sort_values(["date", "realtime_start"])
    .drop_duplicates(subset=["date"], keep="last")
    .sort_values("date")
    .reset_index(drop=True)
)

pit_path = raw_dir / "alfred_gdp_asof_2021-06-30.parquet"
pit.to_parquet(pit_path, index=False)

# 7. 输出检查结果
print("\n===== ALFRED Download Summary =====")
print("Total release records:", len(df))
print("Unique observation dates:", df["date"].nunique())
print("Maximum releases for one observation:",
      df.groupby("date").size().max())

print("\n===== Historical Snapshot =====")
print("As-of date:", cutoff.date())
print("Snapshot records:", len(pit))
print(pit.tail(10).to_string(index=False))

print("\n===== Saved Files =====")
print(raw_path)
print(pit_path)

print("\nALFRED test successful!")
