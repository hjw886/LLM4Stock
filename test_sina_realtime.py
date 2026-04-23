import requests
import json
from datetime import datetime

print("测试新浪财经实时行情接口...")

# 测试不同的接口
urls = [
    ("新浪财经实时行情", "http://hq.sinajs.cn/list=sh000001,sz399001,sz399006,sh000016"),
    ("新浪财经指数数据", "http://hq.sinajs.cn/list=s_sh000001,s_sz399001,s_sz399006,s_sh000016"),
]

for name, url in urls:
    try:
        print(f"\n{name}:")
        response = requests.get(url, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Referer': 'http://finance.sina.com.cn',
            'Accept': '*/*'
        }, timeout=10)
        
        print(f"  状态码: {response.status_code}")
        print(f"  数据: {response.text[:300]}")
        
        # 解析数据
        lines = response.text.strip().split('\n')
        for line in lines:
            if '="' in line:
                var_name = line.split('=')[0]
                data_str = line.split('="')[1].rstrip('";')
                parts = data_str.split(',')
                
                if len(parts) >= 3:
                    print(f"  {var_name}: 名称={parts[0]}, 价格={parts[1]}, 昨收={parts[2]}")
    except Exception as e:
        print(f"  错误: {e}")

print("\n" + "="*50)
print("测试东方财富API...")
print("="*50)

# 测试东方财富API
try:
    url = "https://push2.eastmoney.com/api/qt/stock/get"
    params = {
        'ut': 'fa5fd1943c7b386f172d6893dbfba10b',
        'fltt': '2',
        'invt': '2',
        'vett': '1',
        'fields': 'f43,f44,f45,f46,f47,f48,f49,f50,f51,f52,f57,f58,f60,f170',
        'secid': '1.000001'
    }
    
    response = requests.get(url, params=params, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Referer': 'https://quote.eastmoney.com'
    }, timeout=10)
    
    print(f"状态码: {response.status_code}")
    data = response.json()
    print(f"数据: {json.dumps(data, ensure_ascii=False)[:500]}")
except Exception as e:
    print(f"错误: {e}")
