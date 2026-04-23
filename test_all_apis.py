import requests
import json

base_url = 'http://127.0.0.1:5000'

print("="*60)
print("测试所有API接口")
print("="*60)

# 1. 测试大盘指数
print("\n1. 大盘指数 (/api/market_data):")
try:
    response = requests.get(f'{base_url}/api/market_data', timeout=10)
    data = response.json()
    for code, info in data.items():
        print(f"  {info.get('name')}: {info.get('price')} ({info.get('change_percent')}%)")
except Exception as e:
    print(f"  错误: {e}")

# 2. 测试热股数据
print("\n2. 热股数据 (/api/hot_stocks):")
try:
    response = requests.get(f'{base_url}/api/hot_stocks', timeout=10)
    data = response.json()
    if data.get('success') and data.get('data'):
        for stock in data['data'][:3]:
            print(f"  {stock['name']}({stock['code']}): {stock['price']} ({stock['change_percent']}%)")
    else:
        print(f"  失败: {data}")
except Exception as e:
    print(f"  错误: {e}")

# 3. 测试资金流向趋势
print("\n3. 资金流向趋势 (/api/fund_flow_trend):")
try:
    response = requests.get(f'{base_url}/api/fund_flow_trend', timeout=10)
    data = response.json()
    if data.get('success'):
        dates = data.get('dates', [])
        values = data.get('values', [])
        print(f"  数据点数: {len(dates)}")
        if dates and values:
            print(f"  最新: {dates[-1]} = {values[-1]}%")
    else:
        print(f"  失败: {data}")
except Exception as e:
    print(f"  错误: {e}")

# 4. 测试行业资金流向
print("\n4. 行业资金流向 (/api/industry_fund_flow):")
try:
    response = requests.get(f'{base_url}/api/industry_fund_flow', timeout=30)
    data = response.json()
    if data.get('success') and data.get('data'):
        for item in data['data'][:3]:
            print(f"  {item['name']}: 净流入 {item['net']}万")
    else:
        print(f"  失败: {data}")
except Exception as e:
    print(f"  错误: {e}")

# 5. 测试K线数据
print("\n5. K线数据 (/api/kline_data/sh000001):")
try:
    response = requests.get(f'{base_url}/api/kline_data/sh000001', timeout=10)
    data = response.json()
    print(f"  数据条数: {len(data)}")
    if data:
        print(f"  最新: {data[-1]['date']} 收盘 {data[-1]['close']}")
except Exception as e:
    print(f"  错误: {e}")

# 6. 测试龙虎榜
print("\n6. 龙虎榜 (/api/top_holders):")
try:
    response = requests.get(f'{base_url}/api/top_holders', timeout=10)
    data = response.json()
    if data.get('success'):
        print(f"  数据条数: {len(data.get('data', []))}")
    else:
        print(f"  失败: {data}")
except Exception as e:
    print(f"  错误: {e}")

print("\n" + "="*60)
print("测试完成")
print("="*60)
