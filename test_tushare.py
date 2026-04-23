import tushare as ts

# 测试Tushare（使用免费接口，不需要token）
print("测试Tushare免费接口...")

try:
    # 获取上证指数日线数据（免费接口）
    df = ts.get_hist_data('000001', start='2024-01-01', end='2024-12-31')
    if df is not None and not df.empty:
        print(f"成功获取数据: {len(df)} 条")
        print(df.head())
    else:
        print("未获取到数据")
except Exception as e:
    print(f"错误: {e}")

print("\n" + "="*50)

# 测试获取实时行情
try:
    df = ts.get_realtime_quotes('000001')
    if df is not None and not df.empty:
        print(f"\n实时行情:")
        print(df)
    else:
        print("未获取到实时行情")
except Exception as e:
    print(f"获取实时行情错误: {e}")
