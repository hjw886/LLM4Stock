import requests

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'Accept': '*/*',
    'Connection': 'keep-alive'
}

print("检查新浪财经API原始数据...")
sh_url = 'http://hq.sinajs.cn/list=s_sh000001'
sh_response = requests.get(sh_url, headers=headers, timeout=5)
print(f"上证指数原始数据: {sh_response.text}")

sz_url = 'http://hq.sinajs.cn/list=s_sz399001'
sz_response = requests.get(sz_url, headers=headers, timeout=5)
print(f"\n深证成指原始数据: {sz_response.text}")

cyb_url = 'http://hq.sinajs.cn/list=s_sz399006'
cyb_response = requests.get(cyb_url, headers=headers, timeout=5)
print(f"\n创业板指原始数据: {cyb_response.text}")

print("\n" + "="*50)
print("检查腾讯财经API原始数据...")
sh_url2 = 'http://qt.gtimg.cn/q=sh000001'
sh_response2 = requests.get(sh_url2, headers=headers, timeout=5)
print(f"上证指数原始数据: {sh_response2.text}")

sz_url2 = 'http://qt.gtimg.cn/q=sz399001'
sz_response2 = requests.get(sz_url2, headers=headers, timeout=5)
print(f"\n深证成指原始数据: {sz_response2.text}")

cyb_url2 = 'http://qt.gtimg.cn/q=sz399006'
cyb_response2 = requests.get(cyb_url2, headers=headers, timeout=5)
print(f"\n创业板指原始数据: {cyb_response2.text}")

print("\n" + "="*50)
print("检查东方财富北向资金API...")
north_url = 'http://push2.eastmoney.com/api/qt/kamt.np/get'
north_params = {
    'fields1': 'f1,f3,f5',
    'fields2': 'f51,f52,f53,f54,f55,f56,f57,f58'
}
north_response = requests.get(north_url, params=north_params, headers=headers, timeout=5)
print(f"北向资金原始数据: {north_response.text}")
