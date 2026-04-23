import requests
import json

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'Accept': '*/*',
    'Connection': 'keep-alive'
}

# 尝试使用腾讯财经API获取估值数据
print("测试腾讯财经指数估值API...")

# 腾讯财经指数数据
index_codes = ['sh000001', 'sz399001', 'sz399006']

for code in index_codes:
    url = f'http://qt.gtimg.cn/q={code}'
    response = requests.get(url, headers=headers, timeout=10)
    print(f"\n{code} 原始数据: {response.text}")
    
    if 'v_' in response.text:
        values = response.text.split('"')[1].split('~')
        print(f"字段数量: {len(values)}")
        print(f"前40个字段:")
        for i, v in enumerate(values[:40]):
            if v:
                print(f"  [{i}]: {v}")

# 尝试使用理杏仁或聚宽风格的API
print("\n" + "="*50)
print("尝试获取指数估值数据...")

# 东方财富指数详情页API
detail_url = 'http://push2.eastmoney.com/api/qt/stock/get'
params = {
    'secid': '1.000001',
    'fields': 'f43,f44,f45,f46,f47,f48,f49,f50,f51,f52,f53,f54,f55,f56,f57,f58,f59,f60,f61,f62,f108,f109,f110,f111,f112,f113,f114,f115,f116,f117,f118,f119,f120,f121,f122,f123,f124,f125,f126,f127,f128,f129,f130,f131,f132,f133,f134,f135,f136,f137,f138,f139,f140,f141,f142,f143,f144,f145,f146,f147,f148,f149,f150,f151,f152,f153,f154,f155,f156,f157,f158,f159,f160,f161,f162,f163,f164,f165,f166,f167,f168,f169,f170,f171,f172,f173,f174,f175,f176,f177,f178,f179,f180,f181,f182,f183,f184,f185,f186,f187,f188,f189,f190,f191,f192,f193,f194,f195,f196,f197,f198,f199,f200'
}

response = requests.get(detail_url, params=params, headers=headers, timeout=10)
print(f"\n上证指数详情: {response.text[:1000]}")
