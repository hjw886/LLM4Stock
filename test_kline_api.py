import requests

# 测试K线数据API
index_code = 'sh000001'
local_url = f'http://127.0.0.1:5000/api/kline_data/{index_code}'
try:
    response = requests.get(local_url, timeout=10)
    print(f"K线API response status code: {response.status_code}")
    data = response.json()
    print(f"K线数据长度: {len(data)}")
    if data:
        print(f"第一条数据: {data[0]}")
        print(f"最后一条数据: {data[-1]}")
except Exception as e:
    print(f"K线API error: {e}")

# 测试新浪财经API
url = f'http://money.finance.sina.com.cn/quotes_service/api/json_v2.php/CN_MarketData.getKLineData?symbol={index_code}&scale=240&ma=no&datalen=10'
try:
    response = requests.get(url, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }, timeout=10)
    print(f"\n新浪API response status code: {response.status_code}")
    print(f"新浪API response content: {response.text[:500]}...")
except Exception as e:
    print(f"\n新浪API error: {e}")
