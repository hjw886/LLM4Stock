import requests

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'Accept': '*/*',
    'Connection': 'keep-alive'
}

sh_url = 'http://qt.gtimg.cn/q=sh000001'
sh_response = requests.get(sh_url, headers=headers, timeout=5)

if 'v_sh000001=' in sh_response.text:
    values = sh_response.text.split('"')[1].split('~')
    print(f"所有字段:")
    for i, v in enumerate(values):
        if v and v != '0':
            print(f"  [{i}]: {v}")
    
    print(f"\n计算涨跌额:")
    current = float(values[3]) if values[3] else 0
    yesterday = float(values[4]) if values[4] else 0
    change = current - yesterday
    print(f"  当前价: {current}")
    print(f"  昨收价: {yesterday}")
    print(f"  涨跌额: {change}")
    print(f"  涨跌幅: {(change/yesterday*100):.2f}%")
