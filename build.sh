#!/usr/bin/env bash
set -o errexit

python -m pip install --upgrade pip
python -m pip install -r requirements.txt

npm ci
npm run build:css

python manage.py collectstatic --no-input
python manage.py migrate
python manage.py create_admin_from_env
