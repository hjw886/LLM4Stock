import requests
import time

def test_data_change():
    print("测试龙虎榜数据是否变化...")
    
    # 第一次请求
    print("\n第一次请求:")
    response1 = requests.get('http://127.0.0.1:5000/api/top_holders?type=all')
    data1 = response1.json()
    print(f"更新时间: {data1.get('timestamp')}")
    print(f"数据条数: {len(data1.get('data', []))}")
    
    if data1.get('data'):
        print("\n第一次数据:")
        for i, item in enumerate(data1['data'][:3]):
            print(f"{i+1}. {item['name']} ({item['code']}): 机构数量={item['institution_count']}, 持仓市值={item['holdings_value']}亿")
    
    # 等待几秒
    print("\n等待3秒...")
    time.sleep(3)
    
    # 第二次请求
    print("\n第二次请求:")
    response2 = requests.get('http://127.0.0.1:5000/api/top_holders?type=all')
    data2 = response2.json()
    print(f"更新时间: {data2.get('timestamp')}")
    print(f"数据条数: {len(data2.get('data', []))}")
    
    if data2.get('data'):
        print("\n第二次数据:")
        for i, item in enumerate(data2['data'][:3]):
            print(f"{i+1}. {item['name']} ({item['code']}): 机构数量={item['institution_count']}, 持仓市值={item['holdings_value']}亿")
    
    # 测试不同类型
    print("\n\n测试不同机构类型:")
    types = ['all', 'public', 'private', 'social', 'qfii']
    for holder_type in types:
        response = requests.get(f'http://127.0.0.1:5000/api/top_holders?type={holder_type}')
        data = response.json()
        print(f"\n{holder_type}: {len(data.get('data', []))} 条数据")
        if data.get('data'):
            for item in data['data'][:2]:
                print(f"  {item['name']}: 机构数量={item['institution_count']}, 持仓市值={item['holdings_value']}亿")

if __name__ == "__main__":
    test_data_change()