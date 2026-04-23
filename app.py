import importlib.util
import json
import os
from pathlib import Path

import pandas as pd
import requests
from flask import Response


PROJECT_DIR = Path(__file__).resolve().parent
RUNTIME_PYC = PROJECT_DIR / 'app_runtime.pyc'
RUNTIME_STOCK_PAGE = PROJECT_DIR / 'stock_prediction_runtime.html'


def load_runtime_module():
    spec = importlib.util.spec_from_file_location('app_runtime_module', str(RUNTIME_PYC))
    if spec is None or spec.loader is None:
        raise RuntimeError(f'Unable to load compiled runtime from {RUNTIME_PYC}')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


runtime_module = load_runtime_module()
app = runtime_module.app
original_fetch_stock_data = runtime_module.fetch_stock_data
original_request_glm_strategy = runtime_module.request_glm_strategy

GENERIC_FALLBACK_RATIONALES = {
    '基于当前预测方向偏多生成的通用保守执行方案。',
    '基于当前预测方向偏弱生成的通用保守执行方案。',
}


def stock_prediction_runtime_page():
    html = RUNTIME_STOCK_PAGE.read_text(encoding='utf-8')
    return Response(html, mimetype='text/html; charset=utf-8')


def extract_ark_chat_content(payload):
    return (((payload.get('choices') or [{}])[0].get('message') or {}).get('content') or '').strip()


def build_glm_request_sentence_strict(context, question=''):
    indicators = context.get('indicators') or {}
    normalize_text = getattr(runtime_module, 'normalize_text', lambda value: ' '.join(str(value or '').split()))

    compact_context = {
        'code': context.get('stock_code'),
        'name': context.get('stock_name'),
        'current_price': context.get('current_price'),
        'target_price': context.get('target_price'),
        'expected_change_percent': context.get('expected_change_percent'),
        'prediction_window': context.get('prediction_window'),
        'selected_factors': (context.get('selected_factors') or [])[:5],
        'indicators': {
            'RSI': indicators.get('RSI'),
            'MACD': indicators.get('MACD'),
            'MA5': indicators.get('MA5'),
            'MA10': indicators.get('MA10'),
            'MA20': indicators.get('MA20'),
            'BB_Upper': indicators.get('BB_Upper'),
            'BB_Lower': indicators.get('BB_Lower'),
        },
        'recent_history': (context.get('recent_history') or [])[-5:],
        'predicted_path': (context.get('predicted_path') or [])[:5],
        'report_excerpt': normalize_text(context.get('prediction_report_excerpt'))[:280],
        'question': normalize_text(question)[:160] or '结合当前预测结果生成三套可执行策略',
    }

    schema = {
        'reply': '',
        'market_view': '',
        'execution_focus': '',
        'risk_level': '中',
        'strategy_table': [
            {
                'strategy_name': '',
                'market_condition': '',
                'entry_rule': '',
                'position_rule': '',
                'exit_rule': '',
                'holding_period': '',
                'risk_level': '中',
                'confidence': 60,
                'rationale': '',
            }
        ],
        'follow_up': ['', '', ''],
        'disclaimer': '',
    }

    rules = [
        '你是A股股票量化策略助手。',
        '只返回一个合法JSON对象，不要Markdown，不要代码块，不要额外解释，不要省略字段。',
        '必须完整返回 reply、market_view、execution_focus、risk_level、strategy_table、follow_up、disclaimer。',
        'strategy_table 必须恰好返回 3 条策略，不能为空，不能只返回 1 条。',
        '每条策略都必须填写 strategy_name、market_condition、entry_rule、position_rule、exit_rule、holding_period、risk_level、confidence、rationale，且都不能为空。',
        '必须结合给定价格、预测路径、MA/RSI/MACD 等具体数值写策略，不要泛泛而谈。',
        '禁止输出任何“当前预测方向 + 模板化保守方案”这类泛化理由，rationale 必须解释该策略为什么适合当前价位与指标状态。',
        '如果信息不足，也要基于已有价位和指标补全为具体可执行策略，不要返回空数组，不要写“无法判断”或“已切换为本地保守策略”。',
        'reply 要先概括当前市场状态，再说明为什么拆分成这 3 套策略。',
        'execution_focus 只写当前最值得盯的一项信号、价位或条件。',
        'risk_level 只能填写 低、中、高 之一；confidence 必须是 0-100 的整数。',
        'follow_up 必须给出 3 个可以继续追问的问题。',
    ]

    return (
        f'市场上下文：{json.dumps(compact_context, ensure_ascii=False, separators=(",", ":"))}\n'
        f'输出规则：{" ".join(rules)}\n'
        f'JSON模板：{json.dumps(schema, ensure_ascii=False, separators=(",", ":"))}'
    )


def sanitize_strategy_payload(result):
    if not isinstance(result, dict):
        return result

    strategy_rows = result.get('strategy_table')
    if isinstance(strategy_rows, list):
        for index, item in enumerate(strategy_rows, start=1):
            if not isinstance(item, dict):
                continue

            rationale = str(item.get('rationale') or '').strip()
            if (not rationale) or rationale in GENERIC_FALLBACK_RATIONALES or '通用保守执行方案' in rationale:
                strategy_name = str(item.get('strategy_name') or f'策略{index}').strip()
                market_condition = str(item.get('market_condition') or '当前价位与指标状态').strip()
                entry_rule = str(item.get('entry_rule') or '结合关键价位等待入场信号').strip()
                item['rationale'] = f'{strategy_name}围绕{market_condition}设计，核心执行依据是{entry_rule}。'

    return result


def build_cn_symbol(stock_code):
    code = ''.join(ch for ch in str(stock_code).strip() if ch.isdigit())
    if not code:
        return ''
    return f'{"sh" if code.startswith(("5", "6", "9")) else "sz"}{code}'


def fetch_stock_data_with_fallback(stock_code, history_days):
    try:
        result = original_fetch_stock_data(stock_code, history_days)
        if result is not None and len(result) > 0:
            return result
    except Exception:
        pass

    symbol = build_cn_symbol(stock_code)
    if not symbol:
        return None

    try:
        response = requests.get(
            'https://money.finance.sina.com.cn/quotes_service/api/json_v2.php/CN_MarketData.getKLineData',
            params={
                'symbol': symbol,
                'scale': '240',
                'ma': 'no',
                'datalen': max(int(history_days), 30),
            },
            headers={
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
                'Referer': 'https://finance.sina.com.cn/',
            },
            timeout=20,
            proxies={'http': None, 'https': None},
        )
        response.raise_for_status()
        payload = response.json()
        if not isinstance(payload, list) or not payload:
            return None

        df = pd.DataFrame(payload).rename(
            columns={
                'day': 'Date',
                'open': 'Open',
                'high': 'High',
                'low': 'Low',
                'close': 'Close',
                'volume': 'Vol',
            }
        )

        required_columns = ['Date', 'Open', 'High', 'Low', 'Close', 'Vol']
        if any(column not in df.columns for column in required_columns):
            return None

        df = df[required_columns].copy()
        df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
        for column in ['Open', 'High', 'Low', 'Close', 'Vol']:
            df[column] = pd.to_numeric(df[column], errors='coerce')

        df = df.dropna(subset=['Date', 'Open', 'High', 'Low', 'Close']).sort_values('Date').reset_index(drop=True)
        if df.empty:
            return None

        df.attrs['stock_code'] = ''.join(ch for ch in str(stock_code).strip() if ch.isdigit())
        return df.tail(max(int(history_days), 30)).reset_index(drop=True)
    except Exception:
        return None


def request_glm_strategy_with_raw(messages, prediction_context):
    api_key = os.environ.get('ARK_API_KEY', '').strip()
    if not api_key:
        result = original_request_glm_strategy(messages, prediction_context)
        if isinstance(result, dict):
            result.setdefault('raw_content', result.get('reply') or '')
            result.setdefault('raw_mode', 'legacy')
            sanitize_strategy_payload(result)
        return result

    context = runtime_module.summarize_prediction_payload(prediction_context)
    if not context.get('stock_code'):
        raise RuntimeError('请先完成一次股票预测，再使用 GLM-4.7 生成量化策略。')

    normalized_messages = runtime_module.normalize_glm_messages(messages)
    last_question = ''
    for item in reversed(normalized_messages):
        if item.get('role') == 'user':
            last_question = item.get('content') or ''
            break

    payload = {
        'model': os.environ.get('ARK_MODEL', getattr(runtime_module, 'ARK_MODEL', 'glm-4-7-251222')),
        'messages': [{'role': 'user', 'content': runtime_module.build_glm_request_sentence(context, last_question)}],
        'response_format': {'type': 'json_object'},
        'thinking': {'type': 'disabled'},
        'max_completion_tokens': 1100,
        'temperature': 0.1,
        'stream': False,
    }

    ark_base_url = os.environ.get('ARK_BASE_URL', getattr(runtime_module, 'ARK_BASE_URL', 'https://ark.cn-beijing.volces.com/api/v3')).rstrip('/')
    ark_timeout = max(10, int(os.environ.get('ARK_TIMEOUT', str(getattr(runtime_module, 'ARK_TIMEOUT', 30)))))

    try:
        response = runtime_module.session.post(
            f'{ark_base_url}/chat/completions',
            headers={
                'Authorization': f'Bearer {api_key}',
                'Content-Type': 'application/json',
            },
            json=payload,
            timeout=min(ark_timeout, 25),
        )
    except requests.Timeout:
        fallback = runtime_module.build_glm_fallback_result(context, last_question, '方舟响应超时，已切换为本地保守策略。')
        fallback['raw_content'] = ''
        fallback['raw_mode'] = 'fallback-timeout'
        return sanitize_strategy_payload(fallback)

    try:
        response_payload = response.json()
    except ValueError:
        fallback = runtime_module.build_glm_fallback_result(context, last_question, '方舟返回内容解析失败，已切换为本地保守策略。')
        fallback['raw_content'] = response.text if hasattr(response, 'text') else ''
        fallback['raw_mode'] = 'fallback-invalid-json'
        return sanitize_strategy_payload(fallback)

    if response.status_code == 429:
        fallback = runtime_module.build_glm_fallback_result(context, last_question, '方舟当前限流，已切换为本地保守策略。')
        fallback['raw_content'] = extract_ark_chat_content(response_payload)
        fallback['raw_mode'] = 'fallback-rate-limit'
        return sanitize_strategy_payload(fallback)

    if response.status_code != 200:
        error_message = (
            ((response_payload.get('error') or {}).get('message'))
            or response_payload.get('message')
            or f'方舟 API 请求失败，状态码 {response.status_code}'
        )
        raise RuntimeError(getattr(runtime_module, 'normalize_text', str)(error_message))

    raw_content = extract_ark_chat_content(response_payload)
    if not raw_content:
        fallback = runtime_module.build_glm_fallback_result(context, last_question, '方舟返回内容为空，已切换为本地保守策略。')
        fallback['raw_content'] = ''
        fallback['raw_mode'] = 'fallback-empty'
        return sanitize_strategy_payload(fallback)

    try:
        result = runtime_module.parse_glm_strategy_payload(raw_content)
        result['raw_content'] = raw_content
        result['raw_mode'] = 'model'
    except Exception:
        fallback = runtime_module.build_glm_fallback_result(context, last_question, '方舟结构化结果不完整，已切换为本地保守策略。')
        fallback['raw_content'] = raw_content
        fallback['raw_mode'] = 'fallback-parse'
        return sanitize_strategy_payload(fallback)

    if not result.get('strategy_table'):
        fallback = runtime_module.build_glm_fallback_result(context, last_question, '方舟回复过短，已补充本地保守策略。')
        result['strategy_table'] = fallback['strategy_table']
        result['execution_focus'] = result.get('execution_focus') or fallback['execution_focus']
        result['market_view'] = result.get('market_view') or fallback['market_view']
        result['risk_level'] = result.get('risk_level') or fallback['risk_level']
        result['follow_up'] = result.get('follow_up') or fallback['follow_up']
        result['disclaimer'] = result.get('disclaimer') or fallback['disclaimer']
        result['raw_mode'] = 'model+fallback'

    result['model'] = os.environ.get('ARK_MODEL', getattr(runtime_module, 'ARK_MODEL', 'glm-4-7-251222'))
    result['stock_code'] = context.get('stock_code')
    result['stock_name'] = context.get('stock_name')
    return sanitize_strategy_payload(result)


app.view_functions['stock_prediction'] = stock_prediction_runtime_page
runtime_module.session.trust_env = False
runtime_module.fetch_stock_data = fetch_stock_data_with_fallback
runtime_module.build_glm_request_sentence = build_glm_request_sentence_strict
runtime_module.request_glm_strategy = request_glm_strategy_with_raw


if __name__ == '__main__':
    port = int(os.environ.get('PORT', '5000'))
    debug_mode = os.environ.get('FLASK_DEBUG', '').lower() in ('1', 'true', 'yes')
    if hasattr(runtime_module, 'start_background_services'):
        runtime_module.start_background_services()
    app.run(host='0.0.0.0', port=port, threaded=True, use_reloader=debug_mode)
