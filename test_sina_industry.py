import requests
import json

print("测试新浪财经行业数据接口...")

# 1. 获取行业列表
print("\n1. 行业列表:")
try:
    url = "http://vip.stock.finance.sina.com.cn/quotes_service/api/json_v2.php/Market_Center.getHQNodes"
    response = requests.get(url, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }, timeout=10)
    print(f"  状态码: {response.status_code}")
    data = response.json()
    if data and len(data) > 0:
        # 找到新浪行业
        for item in data:
            if isinstance(item, list) and len(item) > 0:
                if '新浪行业' in str(item):
                    print(f"  找到新浪行业节点")
                    print(f"  数据: {json.dumps(item, ensure_ascii=False)[:500]}")
except Exception as e:
    print(f"  错误: {e}")

# 2. 获取具体行业数据
print("\n2. 玻璃行业数据:")
try:
    url = "http://vip.stock.finance.sina.com.cn/quotes_service/api/json_v2.php/Market_Center.getHQNodeData"
    params = {
        'page': 1,
        'num': 10,
        'sort': 'changepercent',
        'asc': 0,
        'node': 'new_blhy'
    }
    response = requests.get(url, params=params, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }, timeout=10)
    print(f"  状态码: {response.status_code}")
    data = response.json()
    if data and len(data) > 0:
        print(f"  数据条数: {len(data)}")
        print(f"  第一条: {data[0]}")
except Exception as e:
    print(f"  错误: {e}")
