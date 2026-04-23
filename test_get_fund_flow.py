import sys
sys.path.append('c:\\Users\\胡嘉玮\\Desktop\\代码\\stock-analysis')

from app import get_fund_flow_data

print("测试获取资金流向数据...")
data = get_fund_flow_data()
print(f"\n结果: {data}")

print("\n详细数据:")
for key, value in data.items():
    print(f"{key}: 净流入={value['net_flow']}亿, 较昨日={value['change']}亿")
