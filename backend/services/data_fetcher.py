"""
数据获取器 - 统一的数据获取接口
封装各种数据源的 API 调用
"""
import requests
import pandas as pd
from typing import Optional, List, Dict
from datetime import datetime, timedelta


class DataFetcher:
    """数据获取器"""

    def __init__(self):
        self.session = requests.Session()
        self.session.trust_env = False
        self.sina_base = 'https://money.finance.sina.com.cn/quotes_service/api/json_v2.php'
        self.eastmoney_base = 'http://push2.eastmoney.com'

    def fetch_stock_history(self, stock_code: str, history_days: int = 90) -> Optional[pd.DataFrame]:
        """
        从新浪财经获取股票历史K线数据
        Args:
            stock_code: 6位股票代码
            history_days: 历史天数
        Returns:
            DataFrame with columns: Date, Open, High, Low, Close, Vol
        """
        symbol = f"sz{stock_code}" if not stock_code.startswith(('sh', 'sz')) else stock_code
        if stock_code.startswith('5') or stock_code.startswith('6') or stock_code.startswith('9'):
            symbol = f"sh{stock_code}"

        url = f"{self.sina_base}/CN_MarketData.getKLineData"
        params = {
            'symbol': symbol,
            'scale': '240',
            'ma': 'no',
            'datalen': max(history_days, 30),
        }
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Referer': 'https://finance.sina.com.cn/',
        }

        try:
            response = self.session.get(
                url,
                params=params,
                headers=headers,
                timeout=20,
                proxies={'http': None, 'https': None}
            )
            response.raise_for_status()
            payload = response.json()

            if not isinstance(payload, list) or not payload:
                return None

            df = pd.DataFrame(payload).rename(columns={
                'day': 'Date',
                'open': 'Open',
                'high': 'High',
                'low': 'Low',
                'close': 'Close',
                'volume': 'Vol',
            })

            required_columns = ['Date', 'Open', 'High', 'Low', 'Close', 'Vol']
            if any(col not in df.columns for col in required_columns):
                return None

            df = df[required_columns].copy()
            df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
            for col in ['Open', 'High', 'Low', 'Close', 'Vol']:
                df[col] = pd.to_numeric(df[col], errors='coerce')

            df = df.dropna(subset=['Date', 'Open', 'High', 'Low', 'Close']).sort_values('Date').reset_index(drop=True)
            df.attrs['stock_code'] = stock_code

            return df.tail(history_days).reset_index(drop=True)
        except Exception as e:
            print(f"获取股票历史数据失败: {e}")
            return None

    def fetch_realtime_quote(self, stock_code: str) -> Optional[Dict]:
        """
        获取股票实时行情
        Args:
            stock_code: 6位股票代码
        Returns:
            实时行情数据字典
        """
        symbol = f"sz{stock_code}" if not stock_code.startswith(('sh', 'sz')) else stock_code
        if stock_code.startswith('5') or stock_code.startswith('6') or stock_code.startswith('9'):
            symbol = f"sh{stock_code}"

        url = f"https://hq.sinajs.cn/list={symbol}"
        headers = {
            'User-Agent': 'Mozilla/5.0',
            'Referer': 'https://finance.sina.com.cn/',
        }

        try:
            response = self.session.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            text = response.text.strip()

            # 解析 sina 格式数据
            # var hq_str_sz000001="平安银行,10.25,10.30,10.15,10.28,10.20,10.25,45678900,48567.00,10.25,10.30,10.15,10.28,10.20,10.25,2024-01-01 12:00:00,,
            match = text.split('="')[1].split('"')[0] if '="'.join(text.split('=')[1:]) else ""
            if not match:
                return None

            parts = match.split(',')
            if len(parts) < 32:
                return None

            return {
                'code': stock_code,
                'name': parts[0],
                'open': float(parts[1]) if parts[1] else 0,
                'high': float(parts[4]) if parts[4] else 0,
                'low': float(parts[5]) if parts[5] else 0,
                'close': float(parts[3]) if parts[3] else 0,
                'volume': float(parts[8]) if parts[8] else 0,
                'amount': float(parts[9]) if parts[9] else 0,
                'price': float(parts[3]) if parts[3] else 0,
                'change': float(parts[3]) - float(parts[2]) if parts[3] and parts[2] else 0,
                'change_percent': ((float(parts[3]) - float(parts[2])) / float(parts[2]) * 100) if parts[3] and parts[2] else 0,
                'timestamp': parts[31] if len(parts) > 31 else '',
            }
        except Exception as e:
            print(f"获取实时行情失败: {e}")
            return None

    def fetch_market_index(self) -> Dict[str, Dict]:
        """
        获取大盘指数行情
        Returns:
            包含上证、深证等指数的字典
        """
        indices = ['sh000001', 'sz399001', 'sz399006', 'sh000300']
        symbols = ','.join(indices)

        url = f"https://hq.sinajs.cn/list={symbols}"
        headers = {
            'User-Agent': 'Mozilla/5.0',
            'Referer': 'https://finance.sina.com.cn/',
        }

        result = {}
        name_map = {
            'sh000001': '上证指数',
            'sz399001': '深证成指',
            'sz399006': '创业板指',
            'sh000300': '沪深300',
        }

        try:
            response = self.session.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            text = response.text.strip()

            for line in text.split('\n'):
                if '=' not in line:
                    continue
                code_part = line.split('=')[0].split('_')[1] if '_' in line.split('=')[0] else line.split('=')[0]
                code = code_part.replace('var hq_str_', '').strip()
                if '"' in line:
                    data = line.split('="')[1].split('"')[0]
                    parts = data.split(',')
                    if len(parts) > 4:
                        price = float(parts[1]) if parts[1] else 0
                        prev_close = float(parts[2]) if parts[2] else 0
                        change = price - prev_close
                        change_pct = (change / prev_close * 100) if prev_close else 0

                        result[code] = {
                            'code': code,
                            'name': name_map.get(code, code),
                            'price': price,
                            'change': change,
                            'change_percent': change_pct,
                        }
        except Exception as e:
            print(f"获取指数行情失败: {e}")

        return result

    def search_stocks(self, keyword: str) -> List[Dict]:
        """
        搜索股票
        Args:
            keyword: 搜索关键字
        Returns:
            匹配的股票列表
        """
        url = f"https://suggest.sinajs.cn/suggest/type=11,12,13,14,15&key={keyword}"
        headers = {
            'User-Agent': 'Mozilla/5.0',
            'Referer': 'https://finance.sina.com.cn/',
        }

        try:
            response = self.session.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            text = response.text.strip()

            # 解析返回数据
            # var suggestvalue ="600519,贵州茅台,sh;000001,平安银行,sz;"
            data = text.split('="')[1].split('"')[0] if '="'.join(text.split('=')[1:]) else ""
            results = []

            for item in data.split(';'):
                parts = item.split(',')
                if len(parts) >= 3:
                    code = parts[0]
                    name = parts[1]
                    market = parts[2]
                    results.append({
                        'code': code,
                        'name': name,
                        'market': market,
                    })
                if len(results) >= 10:
                    break

            return results
        except Exception as e:
            print(f"搜索股票失败: {e}")
            return []
