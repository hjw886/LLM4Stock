import requests
import json

print("测试东方财富历史数据API...")

stock_code = "002518"
# 东方财富历史数据API
url = "http://push2his.eastmoney.com/api/qt/stock/kline/get"

params = {
    'secid': f'0.{stock_code}',
    'fields1': 'f1,f2,f3,f4,f5,f6',
    'fields2': 'f51,f52,f53,f54,f55,f56,f57,f58,f59,f60,f61',
    'klt': '101',
    'fqt': '1',
    'beg': '0',
    'end': '20500101'
}

response = requests.get(url, params=params, headers={
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    'Referer': 'http://quote.eastmoney.com'
}, timeout=10)

print(f"\n状态码: {response.status_code}")
print(f"\n完整响应:")
print(response.text[:2000])

if response.status_code == 200:
    try:
        result = response.json()
        print(f"\nJSON解析成功")
        if 'data' in result and 'klines' in result['data']:
            klines = result['data']['klines']
            print(f"数据条数: {len(klines)}")
            if len(klines) > 0:
                print(f"\n第一条数据:")
                print(klines[0])
        else:
            print(f"\n数据结构:")
            print(json.dumps(result, indent=2, ensure_ascii=False)[:1000])
    except Exception as e:
        print(f"\nJSON解析失败: {e}")
