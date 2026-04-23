import requests
import json

# 测试大盘指数API
url = 'http://127.0.0.1:5000/api/market_data'

try:
    response = requests.get(url, timeout=10)
    print(f'状态码: {response.status_code}')
    data = response.json()
    print(f'\n大盘指数数据:')
    for code, info in data.items():
        print(f"  {info.get('name', code)}: {info.get('price')} ({info.get('change_percent')}%)")
        if 'error' in info:
            print(f"    错误: {info['error']}")
except Exception as e:
    print(f'Error: {e}')

# 测试K线数据
print('\n' + '='*50)
url = 'http://127.0.0.1:5000/api/kline_data/sh000001'

try:
    response = requests.get(url, timeout=10)
    print(f'\nK线数据状态码: {response.status_code}')
    data = response.json()
    print(f'获取到 {len(data)} 条K线数据')
    if len(data) > 0:
        print(f'第一条: {data[0]}')
        print(f'最后一条: {data[-1]}')
except Exception as e:
    print(f'Error: {e}')
