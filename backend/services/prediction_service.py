"""
预测服务 - 股票预测相关业务逻辑
"""
import json
import os
from typing import Dict, List, Optional, Tuple
import requests
from .stock_service import StockService


class PredictionService:
    """预测服务类"""

    def __init__(self):
        self.stock_service = StockService()
        self.session = requests.Session()
        self.session.trust_env = False

    def predict(
        self,
        stock_code: str,
        time_window: int = 20,
        history_days: int = 90,
        factors: List[str] = None
    ) -> Dict:
        """
        股票趋势预测
        Args:
            stock_code: 股票代码
            time_window: 预测天数
            history_days: 历史数据天数
            factors: 技术因子列表
        Returns:
            预测结果
        """
        if factors is None:
            factors = ['ma', 'macd', 'rsi', 'boll', 'volume', 'momentum']

        # 获取历史数据
        df = self.stock_service.get_stock_history(stock_code, history_days)
        if df is None or df.empty:
            raise ValueError(f"无法获取股票 {stock_code} 的历史数据")

        # 计算技术指标
        df = self.stock_service.calculate_indicators(df)

        # 获取实时行情
        realtime = self.stock_service.get_realtime_quote(stock_code)

        # 获取股票名称
        search_result = self.stock_service.search_stocks(stock_code)
        stock_name = search_result[0]['name'] if search_result else stock_code

        # 价格预测
        predictions, dates = self.stock_service.predict_price(df, time_window)
        target_price = predictions[-1] if predictions else 0
        current_price = float(df.tail(1)['Close'].values[0])
        expected_change = ((target_price - current_price) / current_price * 100) if current_price else 0

        # 生成预测报告
        report = self._generate_report(df, predictions, factors)

        return {
            'stock_code': stock_code,
            'stock_name': stock_name,
            'realtime_info': realtime or {},
            'historical_data': df.tail(90).to_dict('records'),
            'predictions': predictions,
            'prediction_dates': dates,
            'prediction_reason': report,
            'selected_factors': factors,
            # 摘要
            'current_price': current_price,
            'target_price': target_price,
            'expected_change': expected_change,
            'confidence': self._calculate_confidence(df, predictions),
            'min_pred': min(predictions) if predictions else 0,
            'max_pred': max(predictions) if predictions else 0,
        }

    def _generate_report(self, df, predictions, factors) -> str:
        """生成预测报告"""
        if df is None or df.empty:
            return "数据不足，无法生成报告。"

        latest = df.tail(1).iloc[0]
        current_price = float(latest['Close'])
        ma20 = float(latest.get('MA20', current_price))
        rsi = float(latest.get('RSI', 50))

        direction = "震荡偏强" if predictions[-1] > current_price else "震荡偏弱"

        report = f"""
<h1>{self} 趋势研报</h1>
<p>基于历史数据分析，该股票当前呈现 <strong>{direction}</strong> 走势。</p>

<h2>当前价位</h2>
<p>现价 <strong>{current_price:.2f}</strong> 元，20日均线 <strong>{ma20:.2f}</strong> 元，
当前价位{'高于' if current_price > ma20 else '低于'}均线，市场 {'偏强' if current_price > ma20 else '偏弱'}。</p>

<h2>技术指标解读</h2>
<p>RSI 指标为 <strong>{rsi:.1f}</strong>，处于{'偏热' if rsi > 70 else '偏冷' if rsi < 30 else '正常'}区间。</p>

<h2>预测结论</h2>
<p>综合考虑历史走势和技术指标，预计未来将呈现 {direction} 走势。投资有风险，决策需谨慎。</p>
"""
        return report

    def _calculate_confidence(self, df, predictions) -> int:
        """计算置信度"""
        if df is None or not predictions:
            return 50

        current_price = float(df.tail(1)['Close'].values[0])
        max_pred = max(predictions)
        min_pred = min(predictions)
        spread = ((max_pred - min_pred) / current_price) * 100 if current_price else 0

        return max(42, min(88, int(86 - spread * 2.4)))
