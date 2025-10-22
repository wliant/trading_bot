#!/bin/bash
set -e

echo "Running database migrations..."
cd /app
alembic upgrade head

echo "Starting bot alphas service..."
exec uvicorn src.main:app --host 0.0.0.0 --port 8080 --reload
