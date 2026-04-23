import requests
import json

print("测试大盘指数数据...")

# 测试新浪财经API
indices = [
    ('上证指数', 'sh000001'),
    ('上证50', 'sh000016'),
    ('深证成指', 'sz399001'),
    ('创业板指', 'sz399006')
]

for name, ticker in indices:
    try:
        url = f"http://hq.sinajs.cn/list={ticker}"
        response = requests.get(url, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Referer': 'http://finance.sina.com.cn'
        }, timeout=10)
        
        if response.status_code == 200:
            content = response.text
            print(f"\n{name} ({ticker}):")
            print(f"  原始数据: {content[:200]}")
            
            if '="' in content:
                data_str = content.split('="')[1].rstrip('";')
                parts = data_str.split(',')
                
                if len(parts) >= 3:
                    index_name = parts[0]
                    current_price = float(parts[1])
                    prev_close = float(parts[2])
                    open_price = float(parts[3])
                    high_price = float(parts[4])
                    low_price = float(parts[5])
                    change = current_price - prev_close
                    change_percent = (change / prev_close * 100) if prev_close > 0 else 0
                    
                    print(f"  名称: {index_name}")
                    print(f"  当前价: {current_price}")
                    print(f"  昨收: {prev_close}")
                    print(f"  开盘: {open_price}")
                    print(f"  最高: {high_price}")
                    print(f"  最低: {low_price}")
                    print(f"  涨跌: {change:.2f}")
                    print(f"  涨跌幅: {change_percent:.2f}%")
    except Exception as e:
        print(f"\n{name} 获取失败: {e}")
