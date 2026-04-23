import requests
import json
from datetime import datetime

# 测试K线数据API
print("测试K线数据API...")
url = "http://127.0.0.1:5000/api/kline_data/sh000001"
response = requests.get(url)
data = response.json()

if data:
    print(f"获取到 {len(data)} 条K线数据")
    # 显示最后几条数据
    print("最近5条数据:")
    for item in data[-5:]:
        print(f"日期: {item['date']}, 收盘价: {item['close']}")
    
    # 检查是否包含今天的数据
    today = datetime.now().strftime('%Y-%m-%d')
    today_data = None
    for item in data:
        if item['date'] == today:
            today_data = item
            break
    
    if today_data:
        print(f"\n今天({today})的数据:")
        print(f"开盘价: {today_data['open']}")
        print(f"最高价: {today_data['high']}")
        print(f"最低价: {today_data['low']}")
        print(f"收盘价: {today_data['close']}")
        print("✓ 成功获取今天的实时数据")
    else:
        print(f"\n✗ 未获取到今天({today})的数据")
else:
    print("✗ 未获取到K线数据")

# 测试市场数据API
print("\n测试市场数据API...")
market_url = "http://127.0.0.1:5000/api/market_data"
market_response = requests.get(market_url)
market_data = market_response.json()

if market_data:
    print("获取到市场数据:")
    for code, info in market_data.items():
        print(f"{info['name']}: {info['price']} ({info['change_percent']}%)")
else:
    print("✗ 未获取到市场数据")
