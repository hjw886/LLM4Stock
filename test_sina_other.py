import requests
import json

print("测试新浪财经其他接口...")

# 1. 测试获取龙虎榜数据
print("\n1. 龙虎榜数据:")
try:
    # 新浪财经龙虎榜接口
    url = "http://vip.stock.finance.sina.com.cn/quotes_service/api/json_v2.php/CN_MarketData.getKLineData"
    print(f"  接口: {url}")
    # 龙虎榜数据可能需要其他接口
except Exception as e:
    print(f"  错误: {e}")

# 2. 测试获取行业资金流向
print("\n2. 行业资金流向:")
try:
    url = "http://vip.stock.finance.sina.com.cn/quotes_service/api/json_v2.php/Market_Center.getHQNodes"
    response = requests.get(url, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }, timeout=10)
    print(f"  状态码: {response.status_code}")
    print(f"  前200字符: {response.text[:200]}")
except Exception as e:
    print(f"  错误: {e}")

# 3. 测试获取个股资金流向
print("\n3. 个股资金流向:")
try:
    # 使用东方财富接口测试
    url = "http://push2.eastmoney.com/api/qt/stock/get"
    params = {
        'ut': 'fa5fd1943c7b386f172d6893dbfba10b',
        'fltt': '2',
        'invt': '2',
        'vett': '1',
        'fields': 'f43,f44,f45,f46,f47,f48,f57,f58,f60,f170',
        'secid': '0.000001'
    }
    response = requests.get(url, params=params, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }, timeout=10)
    print(f"  状态码: {response.status_code}")
    data = response.json()
    if data.get('data'):
        print(f"  数据: {data['data']}")
except Exception as e:
    print(f"  错误: {e}")

# 4. 测试获取热门股票
print("\n4. 热门股票数据:")
try:
    # 新浪财经行情中心
    url = "http://hq.sinajs.cn/list=sh000001,sz399001"
    response = requests.get(url, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Referer': 'http://finance.sina.com.cn'
    }, timeout=10)
    print(f"  状态码: {response.status_code}")
    print(f"  数据: {response.text[:200]}")
except Exception as e:
    print(f"  错误: {e}")
