
from src.api_clients import (
    get_tushare,
    get_fred,
    get_akshare
)

# 1. Tushare
tushare_client = get_tushare()
print("Tushare: initialized successfully")

# 2. FRED
fred_client = get_fred()
print("FRED: initialized successfully")

# 3. AkShare
ak = get_akshare()
print("AkShare version:", ak.__version__)

print("\nAll available API modules initialized!")
