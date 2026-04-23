import requests
import json

print("测试新浪财经龙虎榜和资金流向接口...")

# 1. 尝试获取龙虎榜数据
print("\n1. 龙虎榜数据:")
try:
    # 新浪财经龙虎榜
    url = "http://vip.stock.finance.sina.com.cn/q/api/jsonp.php/varlhb/CN_MarketData.getLHBData"
    response = requests.get(url, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }, timeout=10)
    print(f"  状态码: {response.status_code}")
    print(f"  数据: {response.text[:500]}")
except Exception as e:
    print(f"  错误: {e}")

# 2. 尝试获取资金流向
print("\n2. 个股资金流向:")
try:
    # 新浪财经资金流向
    url = "http://vip.stock.finance.sina.com.cn/quotes_service/api/json_v2.php/CN_MarketData.getKLineData"
    params = {
        'symbol': 'sz000001',
        'scale': 240,
        'ma': 'no',
        'datalen': 10
    }
    response = requests.get(url, params=params, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }, timeout=10)
    print(f"  状态码: {response.status_code}")
    data = response.json()
    if data:
        print(f"  数据条数: {len(data)}")
        print(f"  第一条: {data[0]}")
except Exception as e:
    print(f"  错误: {e}")

# 3. 获取涨幅排行（热股）
print("\n3. 涨幅排行（热股）:")
try:
    # 新浪财经行业板块
    url = "http://vip.stock.finance.sina.com.cn/quotes_service/api/json_v2.php/Market_Center.getHQNodeData"
    params = {
        'page': 1,
        'num': 10,
        'sort': 'changepercent',
        'asc': 0,
        'node': 'hs_a'
    }
    response = requests.get(url, params=params, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }, timeout=10)
    print(f"  状态码: {response.status_code}")
    print(f"  数据: {response.text[:500]}")
except Exception as e:
    print(f"  错误: {e}")
