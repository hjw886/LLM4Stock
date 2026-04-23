import requests

# 测试龙虎榜API
def test_top_holders_api():
    print("测试龙虎榜API...")
    url = "http://127.0.0.1:5000/api/top_holders"
    
    try:
        response = requests.get(url)
        print(f"状态码: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"成功: {data.get('success')}")
            print(f"更新时间: {data.get('timestamp')}")
            
            holders_data = data.get('data', [])
            print(f"获取到 {len(holders_data)} 条龙虎榜数据")
            
            for i, item in enumerate(holders_data[:5]):
                print(f"{i+1}. {item.get('name')} ({item.get('code')}): 机构数量={item.get('institution_count')}, 持仓市值={item.get('holdings_value')}亿, 占比={item.get('holdings_ratio')}%")
        else:
            print(f"请求失败: {response.status_code}")
            print(f"响应内容: {response.text}")
            
    except Exception as e:
        print(f"测试失败: {e}")

if __name__ == "__main__":
    test_top_holders_api()