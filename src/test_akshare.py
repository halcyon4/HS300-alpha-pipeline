
from pathlib import Path
import akshare as ak

ROOT = Path(__file__).resolve().parents[1]

# 获取平安银行历史日线行情
df = ak.stock_zh_a_hist_em(
    symbol="000001",
    period="daily",
    start_date="20250101",
    end_date="20250131",
    adjust=""
)

if df.empty:
    raise RuntimeError("AkShare 未返回行情数据")

print("===== AkShare 行情数据 =====")
print(df.head(10).to_string(index=False))

print("\n记录数量:", len(df))
print("字段:", df.columns.tolist())

# 保存为 Parquet
output = ROOT / "data" / "raw" / "akshare_stock_test.parquet"
output.parent.mkdir(parents=True, exist_ok=True)

df.to_parquet(output, index=False)

print("\nAkShare 测试成功")
print("保存位置:", output)
