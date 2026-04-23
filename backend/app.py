"""
LLM4Stock API 服务入口

前后端分离后的后端 API 服务
提供 REST API 接口供前端调用
"""
import os

# 导入应用核心
from app_runtime import app, session

# 配置
port = int(os.environ.get('PORT', '5000'))
debug_mode = os.environ.get('FLASK_DEBUG', '').lower() in ('1', 'true', 'yes')


if __name__ == '__main__':
    print("=" * 50)
    print("LLM4Stock API 服务")
    print("=" * 50)
    print(f"API 地址: http://127.0.0.1:{port}/api/v1")
    print(f"健康检查: http://127.0.0.1:{port}/api/v1/health")
    print(f"调试模式: {'开启' if debug_mode else '关闭'}")
    print("=" * 50)

    app.run(
        host='0.0.0.0',
        port=port,
        threaded=True,
        use_reloader=debug_mode
    )
