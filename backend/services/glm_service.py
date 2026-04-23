"""
GLM AI 服务 - 生成交易策略
"""
import json
import os
from typing import Dict, List, Optional
import requests


# 默认策略模板
DEFAULT_STRATEGIES = [
    {
        'strategy_name': '趋势跟随策略',
        'market_condition': '当前价位与均线呈现多头排列',
        'entry_rule': '回调至MA5支撑位企稳后入场',
        'position_rule': '轻仓试探，控制在3成以内',
        'exit_rule': '跌破MA20止损，或达到目标位止盈',
        'holding_period': '5-10个交易日',
        'risk_level': '中',
        'confidence': 60,
        'rationale': '趋势跟随策略围绕当前多头排列设计，顺势而为。',
    },
    {
        'strategy_name': '区间震荡策略',
        'market_condition': '股价在布林带中轨附近震荡',
        'entry_rule': '触及布林带下轨企稳买入',
        'position_rule': '分批建仓，首仓2成',
        'exit_rule': '触及布林带上轨止盈，跌破下轨止损',
        'holding_period': '3-7个交易日',
        'risk_level': '低',
        'confidence': 65,
        'rationale': '区间震荡策略基于布林带上下轨设计，适合当前行情。',
    },
    {
        'strategy_name': '突破追涨策略',
        'market_condition': '放量突破前期高点',
        'entry_rule': '放量突破后回踩确认入场',
        'position_rule': '激进型，突破后追入2成仓',
        'exit_rule': '当日涨幅超5%考虑止盈，或回吐50%利润时离场',
        'holding_period': '1-3个交易日',
        'risk_level': '高',
        'confidence': 50,
        'rationale': '突破追涨策略适合短线强势股，但风险较高需严格止损。',
    },
]


class GlmService:
    """GLM AI 服务类"""

    def __init__(self):
        self.session = requests.Session()
        self.session.trust_env = False
        self.base_url = os.environ.get('ZHIPU_BASE_URL', 'https://open.bigmodel.cn/api/paas/v4').rstrip('/')
        self.ark_base_url = os.environ.get('ARK_BASE_URL', 'https://ark.cn-beijing.volces.com/api/v3').rstrip('/')
        self.default_model = 'glm-4-7-251222'

    def generate_strategy(self, context: Dict, question: str = '') -> Dict:
        """
        生成量化交易策略
        Args:
            context: 预测上下文
            question: 用户问题
        Returns:
            策略结果
        """
        # 检查是否配置了 ARK_API_KEY
        api_key = os.environ.get('ARK_API_KEY', '').strip()
        if not api_key:
            return self._build_fallback_result(context, question)

        return self._call_ark_api(context, question, api_key)

    def _call_ark_api(self, context: Dict, question: str, api_key: str) -> Dict:
        """调用方舟 API"""
        payload = {
            'model': os.environ.get('ARK_MODEL', self.default_model),
            'messages': [{
                'role': 'user',
                'content': self._build_prompt(context, question)
            }],
            'response_format': {'type': 'json_object'},
            'thinking': {'type': 'disabled'},
            'max_completion_tokens': 1100,
            'temperature': 0.1,
            'stream': False,
        }

        timeout = max(10, int(os.environ.get('ARK_TIMEOUT', '30')))

        try:
            response = self.session.post(
                f'{self.ark_base_url}/chat/completions',
                headers={
                    'Authorization': f'Bearer {api_key}',
                    'Content-Type': 'application/json',
                },
                json=payload,
                timeout=min(timeout, 25),
            )
            response.raise_for_status()
            result = response.json()

            # 解析返回内容
            raw_content = self._extract_content(result)
            if raw_content:
                return self._parse_strategy_result(raw_content, context)

            return self._build_fallback_result(context, question, '方舟返回内容为空')

        except requests.Timeout:
            return self._build_fallback_result(context, question, '方舟响应超时')
        except Exception as e:
            return self._build_fallback_result(context, question, f'请求失败: {str(e)}')

    def _build_prompt(self, context: Dict, question: str) -> str:
        """构建提示词"""
        compact = {
            'code': context.get('stock_code'),
            'name': context.get('stock_name'),
            'current_price': context.get('current_price'),
            'target_price': context.get('target_price'),
            'expected_change_percent': context.get('expected_change'),
        }

        rules = [
            '你是A股股票量化策略助手。',
            '只返回一个合法JSON对象，不要Markdown。',
            'strategy_table 必须恰好返回 3 条策略。',
            'risk_level 只能填写 低、中、高 之一。',
        ]

        schema = {
            'reply': '',
            'market_view': '',
            'execution_focus': '',
            'risk_level': '中',
            'strategy_table': DEFAULT_STRATEGIES,
            'follow_up': ['', '', ''],
            'disclaimer': '投资有风险，策略仅供参考，不构成投资建议。',
        }

        return (
            f'市场上下文：{json.dumps(compact, ensure_ascii=False)}\n'
            f'输出规则：{" ".join(rules)}\n'
            f'JSON模板：{json.dumps(schema, ensure_ascii=False)}'
        )

    def _extract_content(self, response: Dict) -> str:
        """从响应中提取内容"""
        choices = response.get('choices') or [{}]
        message = choices[0].get('message') or {}
        return (message.get('content') or '').strip()

    def _parse_strategy_result(self, raw_content: str, context: Dict) -> Dict:
        """解析策略结果"""
        try:
            data = json.loads(raw_content)
            return {
                **data,
                'raw_content': raw_content,
                'raw_mode': 'model',
                'stock_code': context.get('stock_code'),
                'stock_name': context.get('stock_name'),
            }
        except json.JSONDecodeError:
            return self._build_fallback_result(context, '', 'JSON解析失败')

    def _build_fallback_result(
        self,
        context: Dict,
        question: str,
        reason: str = '使用本地保守策略'
    ) -> Dict:
        """构建备用策略结果"""
        return {
            'reply': f'{reason}，以下为通用策略建议。',
            'market_view': '基于当前市场状态生成保守策略。',
            'execution_focus': '注意风险控制，控制仓位。',
            'risk_level': '中',
            'strategy_table': DEFAULT_STRATEGIES,
            'follow_up': [
                '请分析该股票的压力位和支撑位',
                '请给出具体的买入价格建议',
                '请分析当前市场整体氛围',
            ],
            'disclaimer': '投资有风险，策略仅供参考，不构成投资建议。',
            'raw_content': '',
            'raw_mode': 'fallback',
            'stock_code': context.get('stock_code'),
            'stock_name': context.get('stock_name'),
        }
