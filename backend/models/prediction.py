"""
预测相关数据模型
"""
from dataclasses import dataclass, field
from typing import List, Dict, Optional


@dataclass
class Strategy:
    """交易策略"""
    strategy_name: str = ""
    market_condition: str = ""
    entry_rule: str = ""
    position_rule: str = ""
    exit_rule: str = ""
    holding_period: str = ""
    risk_level: str = "中"
    confidence: int = 60
    rationale: str = ""


@dataclass
class PredictionResult:
    """预测结果"""
    stock_code: str = ""
    stock_name: str = ""
    realtime_info: Dict = field(default_factory=dict)
    historical_data: List = field(default_factory=list)
    predictions: List = field(default_factory=list)
    prediction_dates: List = field(default_factory=list)
    prediction_reason: str = ""
    selected_factors: List = field(default_factory=list)

    # 摘要信息
    current_price: float = 0.0
    target_price: float = 0.0
    expected_change: float = 0.0
    confidence: int = 50
    min_pred: float = 0.0
    max_pred: float = 0.0


@dataclass
class GlmStrategyResult:
    """GLM 策略结果"""
    reply: str = ""
    market_view: str = ""
    execution_focus: str = ""
    risk_level: str = "中"
    strategy_table: List[Strategy] = field(default_factory=list)
    follow_up: List[str] = field(default_factory=list)
    disclaimer: str = ""
    raw_content: str = ""
    raw_mode: str = "model"
    model: str = ""
    stock_code: str = ""
    stock_name: str = ""
