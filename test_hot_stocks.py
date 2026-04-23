import requests

def test_hot_stocks_api():
    print("测试龙虎榜热股API...")
    url = "http://127.0.0.1:5000/api/hot_stocks"
    
    try:
        response = requests.get(url)
        print(f"状态码: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"成功: {data.get('success')}")
            print(f"更新时间: {data.get('timestamp')}")
            
            hot_stocks_data = data.get('data', [])
            print(f"获取到 {len(hot_stocks_data)} 条热股数据")
            
            if hot_stocks_data:
                print("\n前10名热股:")
                for i, stock in enumerate(hot_stocks_data[:10], 1):
                    print(f"{i}. {stock['name']} ({stock['code']}): 价格={stock['price']}, 涨跌幅={stock['change_percent']}%, 热度={stock['hot_score']}")
                
                print("\n按涨跌幅排序:")
                sorted_by_change = sorted(hot_stocks_data, key=lambda x: x['change_percent'], reverse=True)
                for i, stock in enumerate(sorted_by_change[:5], 1):
                    print(f"{i}. {stock['name']}: 涨跌幅={stock['change_percent']}%")
                
                print("\n按成交额排序:")
                sorted_by_amount = sorted(hot_stocks_data, key=lambda x: x['amount'], reverse=True)
                for i, stock in enumerate(sorted_by_amount[:5], 1):
                    print(f"{i}. {stock['name']}: 成交额={stock['amount']}亿")
            else:
                print("未获取到热股数据")
        else:
            print(f"请求失败: {response.status_code}")
            
    except Exception as e:
        print(f"测试失败: {e}")

if __name__ == "__main__":
    test_hot_stocks_api()