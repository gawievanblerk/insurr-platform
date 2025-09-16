#!/bin/bash

# Insurr Platform - Development Entrypoint Script

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}🚀 Starting Insurr Platform Development Environment${NC}"

# Wait for database to be ready
echo -e "${YELLOW}⏳ Waiting for database...${NC}"
while ! nc -z db 5432; do
  sleep 0.1
done
echo -e "${GREEN}✅ Database is ready!${NC}"

# Wait for Redis to be ready
echo -e "${YELLOW}⏳ Waiting for Redis...${NC}"
while ! nc -z redis 6379; do
  sleep 0.1
done
echo -e "${GREEN}✅ Redis is ready!${NC}"

# Run database migrations
echo -e "${YELLOW}🔄 Running database migrations...${NC}"
python manage.py migrate --noinput

# Create superuser if it doesn't exist
echo -e "${YELLOW}👤 Creating superuser if needed...${NC}"
python manage.py shell -c "
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(is_superuser=True).exists():
    User.objects.create_superuser('admin', 'admin@kgalife.com', 'admin123')
    print('Superuser created: admin/admin123')
else:
    print('Superuser already exists')
"

# Load initial data if database is empty
echo -e "${YELLOW}📊 Loading initial data if needed...${NC}"
python manage.py shell -c "
from apps.policies.models import Product
if Product.objects.count() == 0:
    print('Loading initial data...')
    # Add initial data loading here
else:
    print('Initial data already loaded')
"

# Collect static files in production mode
if [ "$DEBUG" = "False" ]; then
    echo -e "${YELLOW}📁 Collecting static files...${NC}"
    python manage.py collectstatic --noinput
fi

echo -e "${GREEN}🎉 Setup complete! Starting application...${NC}"

# Execute the main command
exec "$@"