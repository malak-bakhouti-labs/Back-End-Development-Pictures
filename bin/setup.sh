#!/usr/bin/env bash
set -euo pipefail
python3.9 -m venv --system-site-packages "$HOME/.virtualenvs/backend-pics-venv"
source "$HOME/.virtualenvs/backend-pics-venv/bin/activate"
python --version
python -c "import flask, pytest, requests" || python -m pip install Flask==3.0.3 pytest==8.3.3 requests
echo "Environment setup completed: backend-pics-venv"
