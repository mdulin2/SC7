#!/bin/bash

echo "Initializing databases..."
python3 database.py

echo "Starting gunicorn..."
exec gunicorn --workers 8 --bind 0.0.0.0:8000 --timeout 120 app:app
