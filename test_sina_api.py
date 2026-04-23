import requests
import json

# 测试新浪财经API
stock_code = '000001'
ticker = f'sz{stock_code}'
url = f'http://money.finance.sina.com.cn/quotes_service/api/json_v2.php/CN_MarketData.getKLineData?symbol={ticker}&scale=240&ma=no&datalen=365'

print(f'请求URL: {url}')

try:
    response = requests.get(url, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }, timeout=10)

    print(f'状态码: {response.status_code}')
    print(f'内容类型: {response.headers.get("content-type")}')
    print(f'内容长度: {len(response.text)}')
    print(f'前500字符: {response.text[:500]}')

    if response.status_code == 200:
        try:
            data = response.json()
            print(f'\n成功获取数据条数: {len(data)}')
            if len(data) > 0:
                print(f'第一条数据: {data[0]}')
                print(f'最后一条数据: {data[-1]}')
        except Exception as e:
            print(f'解析JSON失败: {e}')
            print(f'响应内容: {response.text}')
except Exception as e:
    print(f'请求失败: {e}')
