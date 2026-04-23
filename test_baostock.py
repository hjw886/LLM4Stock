import baostock as bs
from datetime import datetime, timedelta

lg = bs.login()
print('登录结果:', lg.error_msg)

# 获取最近一个交易日（今天可能是周末）
today = datetime.now()
# 如果是周末，回退到周五
if today.weekday() >= 5:  # 5=周六, 6=周日
    days_back = today.weekday() - 4  # 回退到周五
    trade_date = today - timedelta(days=days_back)
else:
    trade_date = today

trade_date_str = trade_date.strftime('%Y-%m-%d')
print(f'查询日期: {trade_date_str}')

rs = bs.query_all_stock(day=trade_date_str)
print('查询结果:', rs.error_msg)

count = 0
stocks = []
while (rs.error_code == '0') & rs.next() and count < 5:
    stocks.append(rs.get_row_data())
    count += 1

print('前5只股票:', stocks)

# 测试获取第一只股票的K线数据
if stocks:
    code = stocks[0][0]
    print(f'\n查询股票 {code} 的K线数据...')
    k_rs = bs.query_history_k_data_plus(code,
        "date,code,open,high,low,close,preclose,volume,amount,turn,pctChg",
        start_date=trade_date_str, end_date=trade_date_str, frequency="d", adjustflag="3")
    print('K线查询结果:', k_rs.error_msg)
    if k_rs.error_code == '0':
        data = k_rs.get_row_data()
        print('K线数据:', data)

bs.logout()
