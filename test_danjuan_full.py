import requests
import json

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'Accept': 'application/json, text/plain, */*',
    'Referer': 'https://danjuanapp.com/',
    'Origin': 'https://danjuanapp.com'
}

# 测试蛋卷基金估值API - 获取完整数据
danjuan_url = 'https://danjuanapp.com/djapi/index_eva/dj'
response = requests.get(danjuan_url, headers=headers, timeout=10)

data = response.json()

# 查找我们需要的指数
indices = ['沪深300', '上证50', '上证指数', '深证成指', '创业板指', '中证500', '中证1000']

print("找到的指数估值数据:\n")
for item in data['data']['items']:
    name = item.get('name', '')
    for idx in indices:
        if idx in name:
            print(f"{name}:")
            print(f"  PE: {item.get('pe', 'N/A')}")
            print(f"  PB: {item.get('pb', 'N/A')}")
            print(f"  PE百分位: {item.get('pe_percentile', 'N/A')}")
            print(f"  PB百分位: {item.get('pb_percentile', 'N/A')}")
            print(f"  ROE: {item.get('roe', 'N/A')}")
            print(f"  日期: {item.get('date', 'N/A')}")
            print()
            break
