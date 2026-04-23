import requests
import json

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'Accept': '*/*',
    'Connection': 'keep-alive'
}

# 测试东方财富指数估值API
print("测试东方财富指数估值API...")

# 尝试获取指数估值数据
valuation_url = 'http://push2.eastmoney.com/api/qt/ulist.np/get'
params = {
    'secids': '1.000001,0.399001,0.399006',
    'fields': 'f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16,f17,f18,f20,f21,f23,f24,f25,f26,f22,f33,f115,f152,f164,f165,f166,f167,f168,f169,f170,f171,f172,f173,f174,f175,f176,f177,f178,f179,f180,f181,f182,f183,f184,f185,f186,f187,f188,f189,f190,f191,f192,f193,f194,f195,f196,f197,f198,f199,f200'
}

response = requests.get(valuation_url, params=params, headers=headers, timeout=10)
print(f"状态码: {response.status_code}")

try:
    data = response.json()
    print(f"\n返回数据: {json.dumps(data, indent=2, ensure_ascii=False)[:2000]}")
    
    if data.get('data') and data['data'].get('diff'):
        print(f"\n解析数据:")
        for item in data['data']['diff']:
            print(f"  代码: {item.get('f12')}, 名称: {item.get('f14')}")
            print(f"  所有字段: {list(item.keys())}")
            print(f"  f9: {item.get('f9')}, f10: {item.get('f10')}, f23: {item.get('f23')}")
except Exception as e:
    print(f"解析失败: {e}")
    print(f"原始响应: {response.text[:500]}")
