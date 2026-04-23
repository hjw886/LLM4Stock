import requests
import json

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'Accept': 'application/json, text/plain, */*',
    'Referer': 'https://danjuanapp.com/',
    'Origin': 'https://danjuanapp.com'
}

# 测试蛋卷基金估值API
print("测试蛋卷基金估值API...")

danjuan_url = 'https://danjuanapp.com/djapi/index_eva/dj'
response = requests.get(danjuan_url, headers=headers, timeout=10)

print(f"状态码: {response.status_code}")
print(f"\n响应内容:\n{json.dumps(response.json(), indent=2, ensure_ascii=False)[:3000]}")
