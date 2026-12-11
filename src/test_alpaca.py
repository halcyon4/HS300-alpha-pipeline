
from src.api_clients import get_alpaca

client = get_alpaca()

# 只读取账户信息，不提交订单
account = client.get_account()

print("Account status:", account.status)
print("Paper trading connection successful!")
