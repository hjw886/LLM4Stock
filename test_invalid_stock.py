import requests

url = 'http://127.0.0.1:5000/api/backtest'
data = {
    'stock_code': '999999',  # 无效的股票代码
    'strategy': 'ma',
    'start_date': '2025-01-01',
    'end_date': '2026-03-15',
    'initial_capital': 100
}

print(f"测试无效股票代码: {data['stock_code']}")
print()

try:
    response = requests.post(url, json=data, timeout=30)
    print(f'状态码: {response.status_code}')
    result = response.json()
    print(f'响应: {result}')
except Exception as e:
    print(f'Error: {e}')
