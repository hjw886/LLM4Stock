"""
API 路由 - 提供数据 API 接口
"""
from flask import Blueprint, jsonify, request
from datetime import datetime
from services import StockService, MarketService, PredictionService, GlmService


api_bp = Blueprint('api', __name__, url_prefix='/api/v1')

# 初始化服务
stock_service = StockService()
market_service = MarketService()
prediction_service = PredictionService()
glm_service = GlmService()


# 健康检查
@api_bp.route('/health')
def health_check():
    """健康检查接口"""
    return jsonify({
        'success': True,
        'status': 'healthy',
        'service': 'LLM4Stock API',
        'version': '1.0.0',
        'timestamp': datetime.now().isoformat()
    })


@api_bp.route('/market_all')
def market_all():
    """获取市场概览"""
    try:
        data = market_service.get_market_overview()
        return jsonify(data)
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@api_bp.route('/market_index')
def market_index():
    """获取大盘指数"""
    try:
        data = market_service.get_market_overview()
        return jsonify({'success': True, 'data': data})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@api_bp.route('/hot_stocks')
def hot_stocks():
    """获取热门股票"""
    try:
        data = market_service.get_hot_stocks()
        return jsonify(data)
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@api_bp.route('/fund_flow')
def fund_flow():
    """获取资金流向"""
    try:
        data = market_service.get_fund_flow()
        return jsonify(data)
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@api_bp.route('/search_stocks')
def search_stocks():
    """搜索股票"""
    try:
        q = request.args.get('q', '')
        if not q or len(q) < 1:
            return jsonify([])

        results = stock_service.search_stocks(q)
        return jsonify(results)
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@api_bp.route('/predict', methods=['POST'])
def predict():
    """股票趋势预测"""
    try:
        data = request.get_json()
        stock_code = data.get('stock_code', '')
        time_window = int(data.get('time_window', 20))
        history_days = int(data.get('history_days', 90))
        factors = data.get('factors', [])

        if not stock_code or len(stock_code) != 6:
            return jsonify({'success': False, 'error': '请输入有效的6位股票代码'}), 400

        result = prediction_service.predict(
            stock_code=stock_code,
            time_window=time_window,
            history_days=history_days,
            factors=factors
        )

        return jsonify({'success': True, 'data': result})
    except ValueError as e:
        return jsonify({'success': False, 'error': str(e)}), 400
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@api_bp.route('/glm_strategy_chat', methods=['POST'])
def glm_strategy_chat():
    """GLM 策略对话"""
    try:
        data = request.get_json()
        messages = data.get('messages', [])
        prediction_context = data.get('prediction_context', {})

        if not prediction_context.get('stock_code'):
            return jsonify({'success': False, 'error': '请先完成股票预测'}), 400

        last_question = ''
        for item in reversed(messages):
            if item.get('role') == 'user':
                last_question = item.get('content', '')
                break

        result = glm_service.generate_strategy(prediction_context, last_question)

        return jsonify({'success': True, 'data': result})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@api_bp.route('/stock_history/<stock_code>')
def stock_history(stock_code):
    """获取股票历史数据"""
    try:
        history_days = int(request.args.get('days', 90))
        df = stock_service.get_stock_history(stock_code, history_days)

        if df is None or df.empty:
            return jsonify({'success': False, 'error': '无法获取数据'}), 404

        # 计算技术指标
        df = stock_service.calculate_indicators(df)

        return jsonify({
            'success': True,
            'data': df.to_dict('records')
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500
