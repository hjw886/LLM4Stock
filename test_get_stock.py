import requests
import pandas as pd
from datetime import datetime, timedelta

def get_stock_data(stock_code, days=365):
    """获取股票历史数据（使用新浪财经接口）"""
    try:
        # 构建新浪财经历史数据URL
        if stock_code.startswith('6'):
            ticker = f"sh{stock_code}"  # 上交所
        else:
            ticker = f"sz{stock_code}"  # 深交所
        
        # 使用新浪财经获取历史数据
        datalen = min(days, 1023)
        url = f'http://money.finance.sina.com.cn/quotes_service/api/json_v2.php/CN_MarketData.getKLineData?symbol={ticker}&scale=240&ma=no&datalen={datalen}'
        
        print(f"正在获取 {stock_code} 的历史数据，请求 {datalen} 条...")
        
        response = requests.get(url, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }, timeout=10)
        
        data = response.json()
        stock_data = []
        
        if data and len(data) > 0:
            print(f"成功获取 {stock_code} 的 {len(data)} 条真实数据")
            for item in data:
                stock_data.append({
                    'Date': item['day'],
                    'Open': float(item['open']),
                    'High': float(item['high']),
                    'Low': float(item['low']),
                    'Close': float(item['close']),
                    'Volume': int(item['volume'])
                })
        
        return stock_data
        
    except Exception as e:
        print(f"获取股票数据失败: {e}")
        return []

# 测试
stock_data = get_stock_data('000001', days=365)
print(f"\n获取到 {len(stock_data)} 条数据")
if len(stock_data) > 0:
    print(f"第一条: {stock_data[0]}")
    print(f"最后一条: {stock_data[-1]}")
