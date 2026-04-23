"""
数据格式化工具
"""


def format_money(value: float, signed: bool = True) -> str:
    """
    格式化金额显示
    Args:
        value: 金额（单位：元）
        signed: 是否显示正负符号
    Returns:
        如 "+12.34亿" 或 "-5.67亿"
    """
    billion = value / 100000000
    prefix = "+" if signed and billion > 0 else ""
    return f"{prefix}{billion:.2f}亿"


def format_percent(value: float, digits: int = 2, signed: bool = True) -> str:
    """
    格式化百分比显示
    Args:
        value: 百分比值（如 5.5 表示 5.5%）
        digits: 小数位数
        signed: 是否显示正负符号
    Returns:
        如 "+5.50%" 或 "-3.21%"
    """
    prefix = "+" if signed and value > 0 else ""
    return f"{prefix}{value:.{digits}f}%"


def format_number(value: float, digits: int = 2) -> str:
    """
    格式化数字显示
    Args:
        value: 数值
        digits: 小数位数
    Returns:
        如 "12.34" 或 "--"
    """
    import math
    if not math.isfinite(value):
        return "--"
    return f"{value:.{digits}f}"


def format_wan_yi(value: float) -> str:
    """
    格式化万/亿单位
    Args:
        value: 金额（单位：元）
    Returns:
        如 "1.23万" 或 "456.78亿"
    """
    if abs(value) >= 10000:
        return f"{(value / 10000):.2f}万"
    return f"{value:.2f}亿"


def signed(value: float, digits: int = 2, suffix: str = "") -> str:
    """
    带符号的数字格式化
    Args:
        value: 数值
        digits: 小数位数
        suffix: 后缀
    Returns:
        如 "+12.34" 或 "-5.67亿"
    """
    import math
    if not math.isfinite(value):
        return "--"
    prefix = "+" if value > 0 else ""
    return f"{prefix}{value:.{digits}f}{suffix}"
