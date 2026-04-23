"""
健康检查路由 - 提供服务健康状态
"""
from flask import Blueprint, jsonify
from datetime import datetime


health_bp = Blueprint('health', __name__, url_prefix='/api/v1')


@health_bp.route('/health')
def health_check():
    """健康检查接口"""
    return jsonify({
        'success': True,
        'status': 'healthy',
        'service': 'LLM4Stock API',
        'version': '1.0.0',
        'timestamp': datetime.now().isoformat()
    })
