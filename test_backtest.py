import requests
import json


def test_backtest_api():
    print("测试回测API...")
    url = "http://127.0.0.1:5000/api/backtest"
    
    payload = {
        "stock_code": "002518",
        "strategy": "ai",
        "start_date": "2023-01-01",
        "end_date": "2024-12-31",
        "initial_capital": 1000000
    }
    
    try:
        response = requests.post(url, json=payload)
        print(f"状态码: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"成功: {data.get('success')}")
            print(f"更新时间: {data.get('timestamp')}")
            
            if data.get('success'):
                backtest_data = data.get('data', {})
                print(f"股票代码: {backtest_data.get('stock_code')}")
                print(f"策略: {backtest_data.get('strategy')}")
                print(f"总收益率: {backtest_data.get('total_return')}%")
                print(f"年化收益率: {backtest_data.get('annual_return')}%")
                print(f"最大回撤: {backtest_data.get('max_drawdown')}%")
                print(f"夏普比率: {backtest_data.get('sharpe_ratio')}")
                print(f"胜率: {backtest_data.get('win_rate')}%")
                print(f"交易次数: {backtest_data.get('trade_count')}")
                print(f"最终资金: {backtest_data.get('final_capital')}")
                print(f"交易记录数: {len(backtest_data.get('trades', []))}")
                print("\n回测成功!")
            else:
                print(f"错误: {data.get('error')}")
        else:
            print(f"请求失败: {response.text}")
    except Exception as e:
        print(f"异常: {e}")


if __name__ == "__main__":
    test_backtest_api()
