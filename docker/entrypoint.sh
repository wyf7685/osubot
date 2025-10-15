#! /usr/bin/env sh
set -e

# Start Gunicorn
gunicorn -k "uvicorn.workers.UvicornWorker" -c "/gunicorn_conf.py" "bot:app"
