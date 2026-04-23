import requests
import json

print("测试新浪财经历史数据API...")

stock_code = "002518"
# 新浪财经历史数据API
url = f"http://money.finance.sina.com.cn/quotes_service/api/json_v2.php/CN_MarketData.getKLineData"

params = {
    'symbol': stock_code,
    'scale': '240',
    'ma': 'no',
    'datalen': '120'
}

response = requests.get(url, params=params, headers={
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}, timeout=10)

print(f"\n状态码: {response.status_code}")
print(f"\n完整响应:")
print(response.text[:2000])

if response.status_code == 200:
    try:
        result = response.json()
        print(f"\nJSON解析成功，数据条数: {len(result) if isinstance(result, list) else 0}")
        if isinstance(result, list) and len(result) > 0:
            print(f"\n第一条数据:")
            print(json.dumps(result[0], indent=2, ensure_ascii=False))
    except Exception as e:
        print(f"\nJSON解析失败: {e}")
