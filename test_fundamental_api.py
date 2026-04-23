import requests

# 测试基本面估值API
url = 'http://127.0.0.1:5000/api/fundamental_valuation'

try:
    response = requests.get(url, timeout=10)
    print(f"状态码: {response.status_code}")
    print(f"响应内容: {response.text}")
    
    if response.status_code == 200:
        data = response.json()
        print("\n解析后的数据:")
        for key, value in data.items():
            print(f"{key}: {value}")
except Exception as e:
    print(f"请求失败: {e}")