import requests
import json

# 测试东方财富指数API
indices = {
    'sh000001': {'secid': '1.000001', 'name': '上证指数'},
    'sz399001': {'secid': '0.399001', 'name': '深证成指'},
}

for code, info in indices.items():
    url = f"https://push2.eastmoney.com/api/qt/stock/get"
    params = {
        'ut': 'fa5fd1943c7b386f172d6893dbfba10b',
        'fltt': '2',
        'invt': '2',
        'vett': '1',
        'fields': 'f43,f44,f45,f46,f47,f48,f57,f58,f60,f170',
        'secid': info['secid']
    }
    
    try:
        response = requests.get(url, params=params, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }, timeout=10)
        
        data = response.json()
        print(f"\n{info['name']} 原始数据:")
        print(json.dumps(data, indent=2, ensure_ascii=False)[:1000])
    except Exception as e:
        print(f"获取 {info['name']} 失败: {e}")
