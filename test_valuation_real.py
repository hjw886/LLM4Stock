import requests
import json

# 测试获取估值数据API
url = 'http://127.0.0.1:5000/api/fundamental_valuation'
response = requests.get(url, timeout=10)

print(f"状态码: {response.status_code}")
print(f"\n估值数据:")
data = response.json()
for index, values in data.items():
    print(f"\n{index}:")
    print(f"  PE: {values.get('pe', 'N/A')}")
    print(f"  PB: {values.get('pb', 'N/A')}")
    print(f"  PE历史分位: {values.get('pe_percentile', 'N/A')}%")
    print(f"  PB历史分位: {values.get('pb_percentile', 'N/A')}%")
