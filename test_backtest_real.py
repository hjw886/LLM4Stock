import requests
import json

url = 'http://127.0.0.1:5000/api/backtest'
data = {
    'stock_code': '000001',
    'strategy': 'ma',
    'start_date': '2025-01-01',
    'end_date': '2026-03-15',
    'initial_capital': 100
}

print(f"测试股票: {data['stock_code']}")
print(f"回测区间: {data['start_date']} 到 {data['end_date']}")
print()

try:
    response = requests.post(url, json=data, timeout=30)
    print(f'状态码: {response.status_code}')
    result = response.json()
    
    if result.get('success'):
        data = result['data']
        print(f"\n回测结果:")
        print(f"  股票代码: {data.get('stock_code')}")
        print(f"  策略: {data.get('strategy')}")
        print(f"  总收益率: {data.get('total_return')}%")
        print(f"  年化收益率: {data.get('annual_return')}%")
        print(f"  最大回撤: {data.get('max_drawdown')}%")
        print(f"  夏普比率: {data.get('sharpe_ratio')}")
        print(f"  胜率: {data.get('win_rate')}%")
        print(f"  交易次数: {data.get('trade_count')}")
        print(f"  数据点数: {len(data.get('dates', []))}")
        
        if data.get('trades'):
            print(f"\n交易记录:")
            for trade in data['trades'][:5]:  # 只显示前5条
                print(f"  {trade['date']} {trade['type']} 价格:{trade['price']} 数量:{trade['shares']}")
    else:
        print(f"回测失败: {result.get('error')}")
        
except Exception as e:
    print(f'Error: {e}')
    import traceback
    traceback.print_exc()
