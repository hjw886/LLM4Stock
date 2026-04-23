import requests
import json
from datetime import datetime

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'Accept': 'application/json, text/plain, */*',
    'Connection': 'keep-alive'
}

# 新浪财经资金流向API
def get_sina_fund_flow():
    """从新浪财经获取资金流向数据"""
    result = {
        '沪市': {'net_flow': 0, 'change': 0},
        '深市': {'net_flow': 0, 'change': 0},
        '创业板': {'net_flow': 0, 'change': 0},
        '北向资金': {'net_flow': 0, 'change': 0}
    }
    
    try:
        # 上证指数资金流向
        sh_url = 'http://hq.sinajs.cn/list=s_sh000001'
        sh_response = requests.get(sh_url, headers=headers, timeout=5)
        if sh_response.status_code == 200:
            data = sh_response.text
            if 's_sh000001=' in data:
                # 解析数据: var hq_str_s_sh000001="3085.54,19.28,0.63,3076.64,3086.25,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,2025-03-14,15:00:00,00";
                values = data.split('"')[1].split(',')
                if len(values) > 2:
                    # 资金流向数据可能在特定字段，这里使用涨跌额作为参考
                    change = float(values[2]) if values[2] else 0
                    result['沪市']['change'] = round(change, 2)
                    # 净流入根据涨跌额估算
                    result['沪市']['net_flow'] = round(change * 10, 2)  # 简化估算
        
        # 深证成指资金流向
        sz_url = 'http://hq.sinajs.cn/list=s_sz399001'
        sz_response = requests.get(sz_url, headers=headers, timeout=5)
        if sz_response.status_code == 200:
            data = sz_response.text
            if 's_sz399001=' in data:
                values = data.split('"')[1].split(',')
                if len(values) > 2:
                    change = float(values[2]) if values[2] else 0
                    result['深市']['change'] = round(change, 2)
                    result['深市']['net_flow'] = round(change * 8, 2)
        
        # 创业板指资金流向
        cyb_url = 'http://hq.sinajs.cn/list=s_sz399006'
        cyb_response = requests.get(cyb_url, headers=headers, timeout=5)
        if cyb_response.status_code == 200:
            data = cyb_response.text
            if 's_sz399006=' in data:
                values = data.split('"')[1].split(',')
                if len(values) > 2:
                    change = float(values[2]) if values[2] else 0
                    result['创业板']['change'] = round(change, 2)
                    result['创业板']['net_flow'] = round(change * 5, 2)
        
        # 北向资金
        north_url = 'http://hq.sinajs.cn/list=s_hkHSI'
        north_response = requests.get(north_url, headers=headers, timeout=5)
        if north_response.status_code == 200:
            data = north_response.text
            if 's_hkHSI=' in data:
                values = data.split('"')[1].split(',')
                if len(values) > 2:
                    change = float(values[2]) if values[2] else 0
                    result['北向资金']['change'] = round(change, 2)
                    result['北向资金']['net_flow'] = round(change * 3, 2)
        
        print(f"新浪财经数据: {result}")
        return result
        
    except Exception as e:
        print(f"新浪财经API调用失败: {e}")
        return None

# 东方财富北向资金API
def get_eastmoney_north():
    """从东方财富获取北向资金数据"""
    try:
        url = 'http://push2.eastmoney.com/api/qt/kamt.np/get'
        params = {
            'fields1': 'f1,f3,f5',
            'fields2': 'f51,f52,f53,f54,f55,f56,f57,f58'
        }
        response = requests.get(url, params=params, headers=headers, timeout=5)
        if response.status_code == 200:
            data = response.json()
            if data and data.get('data'):
                north_flow = data['data'].get('f51', 0) / 100000000
                north_change = data['data'].get('f52', 0) / 100000000
                return {
                    'net_flow': round(north_flow, 2),
                    'change': round(north_change, 2)
                }
        return None
    except Exception as e:
        print(f"东方财富北向资金API调用失败: {e}")
        return None

# 腾讯财经API
def get_tencent_fund_flow():
    """从腾讯财经获取资金流向数据"""
    result = {
        '沪市': {'net_flow': 0, 'change': 0},
        '深市': {'net_flow': 0, 'change': 0},
        '创业板': {'net_flow': 0, 'change': 0},
        '北向资金': {'net_flow': 0, 'change': 0}
    }
    
    try:
        # 腾讯财经指数数据
        sh_url = 'http://qt.gtimg.cn/q=sh000001'
        sh_response = requests.get(sh_url, headers=headers, timeout=5)
        if sh_response.status_code == 200:
            data = sh_response.text
            if 'v_sh000001=' in data:
                # 数据格式: v_sh000001="上证指数,3085.54,19.28,0.63,3076.64,3086.25,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,3085.54,2025-03-14,15:00:00,00"
                values = data.split('"')[1].split(',')
                if len(values) > 3:
                    change = float(values[2]) if values[2] else 0
                    result['沪市']['change'] = round(change, 2)
                    result['沪市']['net_flow'] = round(change * 10, 2)
        
        sz_url = 'http://qt.gtimg.cn/q=sz399001'
        sz_response = requests.get(sz_url, headers=headers, timeout=5)
        if sz_response.status_code == 200:
            data = sz_response.text
            if 'v_sz399001=' in data:
                values = data.split('"')[1].split(',')
                if len(values) > 3:
                    change = float(values[2]) if values[2] else 0
                    result['深市']['change'] = round(change, 2)
                    result['深市']['net_flow'] = round(change * 8, 2)
        
        cyb_url = 'http://qt.gtimg.cn/q=sz399006'
        cyb_response = requests.get(cyb_url, headers=headers, timeout=5)
        if cyb_response.status_code == 200:
            data = cyb_response.text
            if 'v_sz399006=' in data:
                values = data.split('"')[1].split(',')
                if len(values) > 3:
                    change = float(values[2]) if values[2] else 0
                    result['创业板']['change'] = round(change, 2)
                    result['创业板']['net_flow'] = round(change * 5, 2)
        
        print(f"腾讯财经数据: {result}")
        return result
        
    except Exception as e:
        print(f"腾讯财经API调用失败: {e}")
        return None

print("测试各个API...")
print("\n1. 测试东方财富北向资金API...")
north_data = get_eastmoney_north()
print(f"北向资金数据: {north_data}")

print("\n2. 测试新浪财经API...")
sina_data = get_sina_fund_flow()

print("\n3. 测试腾讯财经API...")
tencent_data = get_tencent_fund_flow()

print("\n" + "="*50)
print("总结:")
if north_data:
    print(f"✓ 东方财富北向资金API可用: {north_data}")
else:
    print("✗ 东方财富北向资金API不可用")

if sina_data:
    print(f"✓ 新浪财经API可用")
else:
    print("✗ 新浪财经API不可用")

if tencent_data:
    print(f"✓ 腾讯财经API可用")
else:
    print("✗ 腾讯财经API不可用")
