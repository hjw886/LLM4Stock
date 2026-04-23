import requests
import json

# 直接测试东方财富API
url = 'http://push2.eastmoney.com/api/qt/ulist.np/get'
params = {
    'secids': '1.000001,0.399001,0.399006',
    'fields': 'f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16,f17,f18,f20,f21,f23,f24,f25,f26,f22,f33,f115,f152'
}
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'Referer': 'https://www.eastmoney.com/',
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
    'Connection': 'keep-alive'
}

try:
    response = requests.get(url, params=params, headers=headers, timeout=10)
    print(f"状态码: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print("\n完整API响应:")
        print(json.dumps(data, indent=2, ensure_ascii=False))
        
        if data and data.get('data') and data['data'].get('diff'):
            print("\n\n各指数的关键字段:")
            for item in data['data']['diff']:
                secid = item.get('f12', '')
                name = item.get('f14', '')
                f2 = item.get('f2')  # 最新价
                f3 = item.get('f3')  # 涨跌幅
                f9 = item.get('f9')  # 市盈率
                f23 = item.get('f23')  # 市净率
                print(f"\n{name} ({secid}):")
                print(f"  最新价(f2): {f2}")
                print(f"  涨跌幅(f3): {f3}")
                print(f"  市盈率(f9): {f9}")
                print(f"  市净率(f23): {f23}")
                print(f"  所有可用字段: {list(item.keys())}")
except Exception as e:
    print(f"请求失败: {e}")
