import requests

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'Accept': '*/*',
    'Connection': 'keep-alive'
}

sh_url = 'http://qt.gtimg.cn/q=sh000001'
sh_response = requests.get(sh_url, headers=headers, timeout=5)
print(f"上证指数原始数据: {sh_response.text}")

if 'v_sh000001=' in sh_response.text:
    values = sh_response.text.split('"')[1].split('~')
    print(f"\n数据字段数量: {len(values)}")
    print(f"前30个字段:")
    for i, v in enumerate(values[:30]):
        print(f"  [{i}]: {v}")
    
    print(f"\n关键字段:")
    print(f"  [0]: {values[0]} - 类型")
    print(f"  [1]: {values[1]} - 名称")
    print(f"  [2]: {values[2]} - 代码")
    print(f"  [3]: {values[3]} - 当前价")
    print(f"  [4]: {values[4]} - 昨收")
    print(f"  [5]: {values[5]} - 今开")
    print(f"  [6]: {values[6]} - 成交量")
    print(f"  [7]: {values[7]} - 成交额")
    
    # 查找涨跌额
    for i, v in enumerate(values):
        if v and ('.' in v or '-' in v):
            try:
                float(v)
                if i > 5 and i < 30:
                    print(f"  [{i}]: {v} - 可能是涨跌额")
            except:
                pass
