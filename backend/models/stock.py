"""
股票相关数据模型
"""
from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime


@dataclass
class Stock:
    """股票基本信息"""
    code: str          # 股票代码，如 "600519"
    name: str          # 股票名称，如 "贵州茅台"
    market: str = ""   # 市场，如 "sh" 或 "sz"
    industry: str = ""  # 所属行业


@dataclass
class StockQuote:
    """股票实时行情"""
    code: str
    name: str
    price: float = 0.0          # 当前价格
    change: float = 0.0         # 涨跌额
    change_percent: float = 0.0 # 涨跌幅 %
    open: float = 0.0           # 开盘价
    high: float = 0.0           # 最高价
    low: float = 0.0            # 最低价
    volume: float = 0.0        # 成交量
    amount: float = 0.0         # 成交额
    turnover: float = 0.0       # 换手率
    timestamp: str = ""          # 时间戳


@dataclass
class StockHistory:
    """股票历史数据"""
    Date: str           # 日期
    Open: float         # 开盘价
    High: float         # 最高价
    Low: float          # 最低价
    Close: float        # 收盘价
    Vol: float          # 成交量
    # 技术指标
    MA5: float = 0.0
    MA10: float = 0.0
    MA20: float = 0.0
    RSI: float = 0.0
    MACD: float = 0.0
    BB_Upper: float = 0.0
    BB_Lower: float = 0.0


@dataclass
class HotStock:
    """热门股票"""
    code: str
    name: str
    rank: int
    price: float
    change_percent: float
    heat: int
    turnover: float = 0.0
    main_net_inflow: float = 0.0
    industry: str = ""
    heat_label: str = ""


@dataclass
class FundFlow:
    """资金流向"""
    main_flow: float = 0.0      # 主力资金净流入
    super_flow: float = 0.0     # 超大单净流入
    large_flow: float = 0.0    # 大单净流入
    medium_flow: float = 0.0    # 中单净流入
    sector_inflow: List = field(default_factory=list)   # 行业流入
    sector_outflow: List = field(default_factory=list)   # 行业流出
    history: List = field(default_factory=list)         # 历史数据
