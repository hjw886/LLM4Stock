import requests
import json

print("测试腾讯财经API...")

# 腾讯财经指数代码
indices = [
    ('上证指数', 'sh000001'),
    ('上证50', 'sh000016'),
    ('深证成指', 'sz399001'),
    ('创业板指', 'sz399006')
]

for name, code in indices:
    try:
        # 腾讯财经API
        url = f"http://qt.gtimg.cn/q={code}"
        
        response = requests.get(url, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Referer': 'http://gu.qq.com'
        }, timeout=10)
        
        print(f"\n{name} ({code}):")
        print(f"  状态码: {response.status_code}")
        print(f"  数据: {response.text[:300]}")
        
        if response.status_code == 200:
            # 解析数据
            if '~' in response.text:
                parts = response.text.strip().split('~')
                if len(parts) > 3:
                    print(f"  名称: {parts[1]}")
                    print(f"  当前价: {parts[3]}")
                    print(f"  昨收: {parts[4]}")
                    print(f"  开盘: {parts[5]}")
                    print(f"  最高: {parts[33]}")
                    print(f"  最低: {parts[34]}")
                    if parts[4] and float(parts[4]) > 0:
                        change = float(parts[3]) - float(parts[4])
                        change_percent = (change / float(parts[4]) * 100)
                        print(f"  涨跌: {change:.2f}")
                        print(f"  涨跌幅: {change_percent:.2f}%")
    except Exception as e:
        print(f"  错误: {e}")
