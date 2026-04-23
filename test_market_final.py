import requests

print("测试腾讯财经大盘指数数据...")

response = requests.get('http://127.0.0.1:5000/api/market_data', timeout=10)
data = response.json()

print("\n大盘指数数据:")
for code, info in data.items():
    print(f"  {info.get('name')}: {info.get('price')} ({info.get('change_percent')}%)")
    if 'error' in info:
        print(f"    错误: {info['error']}")
