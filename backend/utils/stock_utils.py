"""
股票相关工具函数
"""


def build_cn_symbol(stock_code: str) -> str:
    """
    将股票代码转换为新浪财经格式的 symbol
    Args:
        stock_code: 6位股票代码
    Returns:
        如 "sh600519" 或 "sz000001"
    """
    code = ''.join(ch for ch in str(stock_code).strip() if ch.isdigit())
    if not code:
        return ''
    return f"{'sh' if code.startswith(('5', '6', '9')) else 'sz'}{code}"


def normalize_code(text: str) -> str:
    """
    提取并标准化股票代码
    Args:
        text: 股票代码或包含代码的字符串
    Returns:
        6位标准股票代码
    """
    return ''.join(ch for ch in str(text).strip() if ch.isdigit()).zfill(6)[:6]


def is_valid_code(code: str) -> bool:
    """
    检查是否为有效的股票代码
    Args:
        code: 股票代码
    Returns:
        是否有效
    """
    code = normalize_code(code)
    if len(code) != 6:
        return False
    # 上交所: 5, 6, 9 开头
    # 深交所: 0, 1, 3 开头
    return code[0] in ('0', '1', '3', '5', '6', '9')


def normalize_text(value) -> str:
    """
    标准化文本（去除多余空白）
    """
    return ' '.join(str(value or '').split())
