$ErrorActionPreference = 'Stop'
New-Item -ItemType Directory -Force test-results, htmlcov | Out-Null
python -m pytest -q --cov=app --cov-report=term-missing --cov-report=html:htmlcov
