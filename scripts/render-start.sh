#!/usr/bin/env bash
set -euo pipefail

python manage.py migrate --noinput
python manage.py seed_demo
exec gunicorn codequest_project.wsgi:application --bind "0.0.0.0:${PORT:-10000}" --workers 2 --threads 2
