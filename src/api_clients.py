
import os
from pathlib import Path

from dotenv import load_dotenv

# 自动定位项目根目录
ROOT = Path(__file__).resolve().parents[1]

# 加载项目环境变量
load_dotenv(ROOT / ".env")


def get_tushare():
    """初始化 Tushare Pro"""
    import tushare as ts

    token = os.getenv("TUSHARE_TOKEN")
    if not token:
        raise ValueError("Missing TUSHARE_TOKEN")

    return ts.pro_api(token)


def get_fred():
    """初始化 FRED API"""
    from fredapi import Fred

    api_key = os.getenv("FRED_API_KEY")
    if not api_key:
        raise ValueError("Missing FRED_API_KEY")

    return Fred(api_key=api_key)


def get_akshare():
    """加载 AkShare"""
    import akshare as ak

    return ak


def get_alpaca():
    """初始化 Alpaca Paper Trading"""
    from alpaca.trading.client import TradingClient

    api_key = os.getenv("ALPACA_API_KEY")
    secret_key = os.getenv("ALPACA_SECRET_KEY")

    if not api_key or not secret_key:
        raise ValueError("Missing Alpaca Paper API credentials")

    return TradingClient(
        api_key=api_key,
        secret_key=secret_key,
        paper=True
    )
