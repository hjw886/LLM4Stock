import importlib.util
import os
from pathlib import Path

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


def stock_prediction_runtime_page():
    html = RUNTIME_STOCK_PAGE.read_text(encoding='utf-8')
    return Response(html, mimetype='text/html; charset=utf-8')


app.view_functions['stock_prediction'] = stock_prediction_runtime_page


if __name__ == '__main__':
    port = int(os.environ.get('PORT', '5000'))
    debug_mode = os.environ.get('FLASK_DEBUG', '').lower() in ('1', 'true', 'yes')
    if hasattr(runtime_module, 'start_background_services'):
        runtime_module.start_background_services()
    app.run(host='0.0.0.0', port=port, threaded=True, use_reloader=debug_mode)
