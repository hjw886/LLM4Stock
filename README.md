# LLM4Stock

`LLM4Stock` is a Flask-based stock analysis project focused on A-share market dashboards, stock trend prediction, quantitative analysis, and supporting market insight pages.

## Features

- Market overview dashboard with linked index, hot stock, and news-oriented entry points
- Stock trend prediction page with structured strategy output and follow-up interaction
- Quant analysis, fund flow, top holders, and fundamental analysis pages
- Multiple test scripts for data-source verification and API experiments
- Optional AI strategy enhancement through the `ARK_API_KEY` environment variable

## Project Structure

```text
.
|-- app.py
|-- app_runtime.pyc
|-- requirements.txt
|-- templates/
|-- static/
|-- dataset/
|-- model/
|-- service/
|-- test_*.py
`-- verify_data.py
```

## Runtime Notes

The current project entrypoint is `app.py`.

At the moment, `app.py` loads the committed runtime artifact `app_runtime.pyc`, so that file is intentionally kept in version control and is not ignored by `.gitignore`.

## Quick Start

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

The default local address is:

```text
http://127.0.0.1:5000
```

If you want to enable the AI strategy path, set:

```powershell
$env:ARK_API_KEY="your_api_key"
```

## Notes

- `dataset/` and `model/` are kept in the repository layout, but large local artifacts are ignored by default.
- Logs, pid files, local tunnel tools, and recovery leftovers are ignored to keep the repository clean.
- If you need additional port forwarding or external access, check `port_forward.py` and the deployment guide in the repository root.
