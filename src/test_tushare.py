from pathlib import Path
import os
import pandas as pd
import tushare as ts
from dotenv import load_dotenv

# 项目根目录
ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")

token = os.getenv("TUSHARE_TOKEN")
if not token:
    raise ValueError("请先在 .env 中配置 TUSHARE_TOKEN")

# 初始化 Tushare
pro = ts.pro_api(token)

# 获取沪深300指数日频行情
df = pro.index_daily(
    ts_code="000300.SH",
    start_date="20250101",
    end_date="20251231"
)

if df.empty:
    raise RuntimeError("未获取到数据，请检查权限和日期")

# 按日期排序
df["trade_date"] = pd.to_datetime(
    df["trade_date"], format="%Y%m%d"
)
df = df.sort_values("trade_date")

# 保存为 Parquet
output = ROOT / "data" / "raw" / "hs300_index_daily.parquet"
output.parent.mkdir(parents=True, exist_ok=True)

df.to_parquet(output, index=False)

print(df.head())
print(f"\n获取 {len(df)} 条记录")
print(f"保存位置: {output}")
