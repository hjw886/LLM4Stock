import requests
import json

print("测试腾讯财经历史数据API...")

stock_code = "002518"
url = f"http://web.ifzq.gtimg.cn/appstock/app/fqkline/get"
params = {
    'param': f"{stock_code},day,2025-11-15,2026-03-15,120,qfq"
}

response = requests.get(url, params=params, headers={
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}, timeout=10)

print(f"\n状态码: {response.status_code}")
print(f"\n完整响应:")
print(response.text[:2000])

if response.status_code == 200:
    try:
        result = response.json()
        print(f"\nJSON解析成功")
        print(f"\nJSON结构:")
        print(json.dumps(result, indent=2, ensure_ascii=False)[:2000])
    except Exception as e:
        print(f"\nJSON解析失败: {e}")
