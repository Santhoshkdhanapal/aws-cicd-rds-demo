#!/bin/bash
pkill -f "app.py" || true
set -a
source /etc/environment
set +a
cd /opt/flask-rds-app
nohup ./venv/bin/python app.py > /var/log/flask-app.log 2>&1 &
