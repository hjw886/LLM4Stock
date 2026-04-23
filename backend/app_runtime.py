"""
LLM4Stock 应用核心模块

模块化重构后的 Flask 应用核心
包含所有业务逻辑、路由和服务初始化
"""
from flask import Flask
from flask_cors import CORS
import os

# 创建 Flask 应用
app = Flask(__name__)

# 配置
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = int(os.environ.get('STATIC_CACHE_MAX_AGE', '3600'))

# 启用 CORS
CORS(app, resources={r"/api/*": {"origins": "*"}})

# 初始化 session（用于 HTTP 请求）
session_requests = None

try:
    import requests
    session_requests = requests.Session()
    session_requests.trust_env = False
except ImportError:
    pass


def normalize_text(value):
    """标准化文本，去除多余空白"""
    return ' '.join(str(value or '').split())


def start_background_services():
    """启动后台服务（如有需要）"""
    pass


# 注册路由 - 仅 API 蓝图（健康检查已包含在 api_bp 中）
from routes import api_bp

app.register_blueprint(api_bp)


# 导入服务类到顶层命名空间
from services import StockService, MarketService, PredictionService, GlmService, DataFetcher

# 导出 session（用于外部 HTTP 请求）
session = session_requests

# 导出关键对象，供外部使用
__all__ = [
    'app',
    'session',
    'normalize_text',
    'start_background_services',
    # 服务类（供外部扩展）
    'StockService',
    'MarketService',
    'PredictionService',
    'GlmService',
    'DataFetcher',
]
