import requests

# 获取真实股票数据
stock_code = '000001'
ticker = f'sz{stock_code}'
url = f'http://money.finance.sina.com.cn/quotes_service/api/json_v2.php/CN_MarketData.getKLineData?symbol={ticker}&scale=240&ma=no&datalen=365'

print(f'获取 {stock_code} 的真实数据')
print(f'URL: {url}')
print()

try:
    response = requests.get(url, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }, timeout=10)
    
    data = response.json()
    print(f'获取到 {len(data)} 条数据')
    print()
    
    if len(data) > 0:
        print('最近10条数据:')
        for item in data[-10:]:
            print(f"  {item['day']}: 开盘{item['open']}, 最高{item['high']}, 最低{item['low']}, 收盘{item['close']}, 成交量{item['volume']}")
        
        print()
        print('数据时间范围:')
        print(f"  第一条: {data[0]['day']}")
        print(f"  最后一条: {data[-1]['day']}")
        
        # 计算价格范围
        prices = [float(item['close']) for item in data]
        print(f"\n价格范围: {min(prices):.2f} - {max(prices):.2f}")
        
except Exception as e:
    print(f'Error: {e}')
