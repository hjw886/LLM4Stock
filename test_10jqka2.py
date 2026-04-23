import requests
import json

print("测试同花顺不同接口...")

# 测试同花顺实时行情
try:
    url = "http://d.10jqka.com/line/hs_000001/01/last.js"
    response = requests.get(url, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Referer': 'http://quote.10jqka.com'
    }, timeout=10)
    
    print(f"接口1 - 状态码: {response.status_code}")
    print(f"数据: {response.text[:300]}")
except Exception as e:
    print(f"接口1 - 错误: {e}")

# 测试同花顺指数数据
try:
    url = "http://d.10jqka.com/line/zs_000001/01/last.js"
    response = requests.get(url, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Referer': 'http://quote.10jqka.com'
    }, timeout=10)
    
    print(f"\n接口2 - 状态码: {response.status_code}")
    print(f"数据: {response.text[:300]}")
except Exception as e:
    print(f"接口2 - 错误: {e}")

# 测试同花顺行情中心
try:
    url = "http://d.10jqka.com/line/zs_000001/01/today.js"
    response = requests.get(url, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Referer': 'http://quote.10jqka.com'
    }, timeout=10)
    
    print(f"\n接口3 - 状态码: {response.status_code}")
    print(f"数据: {response.text[:300]}")
except Exception as e:
    print(f"接口3 - 错误: {e}")

# 测试同花顺实时行情（新接口）
try:
    url = "http://qt.10jqka.com/qt=stock"
    params = {
        'secid': '1.000001'
    }
    response = requests.get(url, params=params, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Referer': 'http://quote.10jqka.com'
    }, timeout=10)
    
    print(f"\n接口4 - 状态码: {response.status_code}")
    print(f"数据: {response.text[:300]}")
except Exception as e:
    print(f"接口4 - 错误: {e}")
