"""
股票服务 - 股票相关业务逻辑
"""
import pandas as pd
import numpy as np
from typing import Optional, List, Dict, Tuple
from .data_fetcher import DataFetcher


class StockService:
    """股票服务类"""

    def __init__(self):
        self.fetcher = DataFetcher()

    def get_stock_history(self, stock_code: str, history_days: int = 90) -> Optional[pd.DataFrame]:
        """
        获取股票历史数据
        Args:
            stock_code: 股票代码
            history_days: 历史天数
        Returns:
            DataFrame
        """
        return self.fetcher.fetch_stock_history(stock_code, history_days)

    def get_realtime_quote(self, stock_code: str) -> Optional[Dict]:
        """
        获取实时行情
        """
        return self.fetcher.fetch_realtime_quote(stock_code)

    def search_stocks(self, keyword: str) -> List[Dict]:
        """
        搜索股票
        """
        return self.fetcher.search_stocks(keyword)

    def calculate_indicators(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        计算技术指标
        """
        if df is None or df.empty:
            return df

        df = df.copy()

        # 移动平均线
        df['MA5'] = df['Close'].rolling(window=5).mean()
        df['MA10'] = df['Close'].rolling(window=10).mean()
        df['MA20'] = df['Close'].rolling(window=20).mean()

        # RSI
        delta = df['Close'].diff()
        gain = delta.where(delta > 0, 0)
        loss = -delta.where(delta < 0, 0)
        avg_gain = gain.rolling(window=14).mean()
        avg_loss = loss.rolling(window=14).mean()
        rs = avg_gain / avg_loss
        df['RSI'] = 100 - (100 / (1 + rs))

        # MACD
        exp1 = df['Close'].ewm(span=12, adjust=False).mean()
        exp2 = df['Close'].ewm(span=26, adjust=False).mean()
        df['MACD'] = exp1 - exp2

        # 布林带
        df['BB_Middle'] = df['Close'].rolling(window=20).mean()
        df['BB_Std'] = df['Close'].rolling(window=20).std()
        df['BB_Upper'] = df['BB_Middle'] + 2 * df['BB_Std']
        df['BB_Lower'] = df['BB_Middle'] - 2 * df['BB_Std']

        return df

    def predict_price(self, df: pd.DataFrame, days: int = 20) -> Tuple[List[float], List[str]]:
        """
        简单价格预测（基于趋势和外推）
        Args:
            df: 历史数据
            days: 预测天数
        Returns:
            (预测价格列表, 预测日期列表)
        """
        if df is None or len(df) < 30:
            return [], []

        recent = df.tail(30)['Close'].values
        current_price = float(recent[-1])

        # 计算趋势（线性回归简化）
        x = np.arange(len(recent))
        slope = np.polyfit(x, recent, 1)[0]

        # 简单外推
        predictions = []
        for i in range(1, days + 1):
            pred = current_price + slope * i * 0.8  # 衰减因子
            predictions.append(round(pred, 2))

        # 生成预测日期
        last_date = df.tail(1)['Date'].values[0]
        dates = pd.date_range(start=last_date, periods=days + 1, freq='D')[1:]
        date_strs = [d.strftime('%Y-%m-%d') for d in dates]

        return predictions, date_strs
