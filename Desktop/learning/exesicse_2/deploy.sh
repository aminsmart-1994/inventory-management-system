#!/bin/bash

# Script deployment برای production
set -e

echo "Starting deployment..."

# Pull latest code
git pull origin main

# Install dependencies
pip install -r requirements.txt

# Run migrations
alembic upgrade head

# Collect static files (اگر دارد)
# python manage.py collectstatic --noinput

# Restart service
sudo systemctl restart your-service-name

echo "Deployment completed successfully!"