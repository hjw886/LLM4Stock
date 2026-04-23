"""
市场相关数据模型
"""
from dataclasses import dataclass, field
from typing import List, Dict, Optional


@dataclass
class MarketIndex:
    """市场指数"""
    code: str
    name: str
    price: float = 0.0
    change: float = 0.0
    change_percent: float = 0.0
    volume: float = 0.0
    amount: float = 0.0


@dataclass
class MarketOverview:
    """市场概览"""
    market: Dict[str, MarketIndex] = field(default_factory=dict)
    kline: Dict[str, List] = field(default_factory=dict)
    updated_at: str = ""


@dataclass
class HotStocksOverview:
    """热门股票概览"""
    stock_count: int = 0
    up_count: int = 0
    down_count: int = 0
    avg_change: float = 0.0
    avg_heat: float = 0.0
    up_ratio: float = 0.0
    hottest_industry: str = ""
    strongest_stock: str = ""


@dataclass
class Sentiment:
    """市场情绪"""
    score: float = 50.0
    label: str = "中性"
    summary: str = ""
    positive_news: int = 0
    negative_news: int = 0
    tracks: Dict = field(default_factory=dict)
    tabs: List = field(default_factory=list)
    active_key: str = ""
