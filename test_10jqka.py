import requests
import json

print("测试同花顺API...")

# 同花顺指数代码
indices = [
    ('上证指数', '000001'),
    ('上证50', '000016'),
    ('深证成指', '399001'),
    ('创业板指', '399006')
]

for name, code in indices:
    try:
        # 同花顺API
        url = f"http://push2.10jqka.com/api/quote/stock?code={code}"
        
        response = requests.get(url, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Referer': 'http://quote.10jqka.com'
        }, timeout=10)
        
        print(f"\n{name} ({code}):")
        print(f"  状态码: {response.status_code}")
        print(f"  数据: {response.text[:500]}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"  JSON数据: {json.dumps(data, ensure_ascii=False)[:500]}")
    except Exception as e:
        print(f"  错误: {e}")

print("\n" + "="*50)
print("测试同花顺其他接口...")
print("="*50)

# 测试同花顺行情接口
try:
    url = "http://q.10jqka.com/index.php"
    params = {
        'mod': 'index',
        'code': '000001'
    }
    
    response = requests.get(url, params=params, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }, timeout=10)
    
    print(f"状态码: {response.status_code}")
    print(f"数据: {response.text[:500]}")
except Exception as e:
    print(f"错误: {e}")
