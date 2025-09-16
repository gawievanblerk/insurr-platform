# Insurr Platform - Makefile
# Development commands for easier project management

.PHONY: help setup install migrate test lint format clean build up down logs shell

# Default target
help: ## Show this help message
	@echo "Insurr Platform - Available Commands:"
	@echo ""
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

# =============================================================================
# SETUP AND INSTALLATION
# =============================================================================
setup: ## Initial project setup
	@echo "🚀 Setting up Insurr Platform..."
	cp .env.example .env
	python -m venv venv
	@echo "Virtual environment created. Activate with: source venv/bin/activate"
	@echo "Then run: make install"

install: ## Install dependencies
	@echo "📦 Installing dependencies..."
	pip install --upgrade pip
	pip install -r requirements/development.txt

install-prod: ## Install production dependencies
	@echo "📦 Installing production dependencies..."
	pip install --upgrade pip
	pip install -r requirements/production.txt

# =============================================================================
# DATABASE OPERATIONS
# =============================================================================
migrate: ## Run database migrations
	@echo "🔄 Running database migrations..."
	python manage.py makemigrations
	python manage.py migrate

makemigrations: ## Create new migrations
	@echo "📝 Creating migrations..."
	python manage.py makemigrations

reset-db: ## Reset database (WARNING: Destroys all data)
	@echo "⚠️  Resetting database..."
	python manage.py flush --noinput
	python manage.py migrate
	python manage.py loaddata fixtures/sample_data.json

# =============================================================================
# DEVELOPMENT SERVER
# =============================================================================
runserver: ## Start development server
	@echo "🌐 Starting development server..."
	python manage.py runserver

shell: ## Open Django shell
	@echo "🐍 Opening Django shell..."
	python manage.py shell_plus

dbshell: ## Open database shell
	@echo "💾 Opening database shell..."
	python manage.py dbshell

# =============================================================================
# CELERY TASKS
# =============================================================================
celery: ## Start Celery worker
	@echo "⚡ Starting Celery worker..."
	celery -A config worker -l info

celery-beat: ## Start Celery beat scheduler
	@echo "⏰ Starting Celery beat..."
	celery -A config beat -l info

flower: ## Start Flower (Celery monitoring)
	@echo "🌸 Starting Flower..."
	celery -A config flower

# =============================================================================
# TESTING
# =============================================================================
test: ## Run all tests
	@echo "🧪 Running tests..."
	python manage.py test

test-coverage: ## Run tests with coverage report
	@echo "🧪 Running tests with coverage..."
	coverage run --source='.' manage.py test
	coverage report
	coverage html

test-load: ## Run load tests
	@echo "⚡ Running load tests..."
	locust -f tests/load_test.py --host=http://localhost:8000

# =============================================================================
# CODE QUALITY
# =============================================================================
lint: ## Run code linting
	@echo "🔍 Running linters..."
	flake8 .
	pylint apps/ config/
	mypy .

format: ## Format code
	@echo "🎨 Formatting code..."
	black .
	isort .

check: ## Run all quality checks
	@echo "✅ Running all quality checks..."
	make lint
	make test
	bandit -r .
	safety check

# =============================================================================
# DOCKER OPERATIONS
# =============================================================================
build: ## Build Docker images
	@echo "🐳 Building Docker images..."
	docker-compose build

up: ## Start all services with Docker
	@echo "🚀 Starting all services..."
	docker-compose up -d

down: ## Stop all services
	@echo "🛑 Stopping all services..."
	docker-compose down

logs: ## Show logs from all services
	@echo "📋 Showing logs..."
	docker-compose logs -f

restart: ## Restart all services
	@echo "🔄 Restarting services..."
	make down
	make up

# Service-specific commands
up-search: ## Start with Elasticsearch
	docker-compose --profile search up -d

up-admin: ## Start with admin tools
	docker-compose --profile admin up -d

# =============================================================================
# DATA MANAGEMENT
# =============================================================================
loaddata: ## Load sample data
	@echo "📊 Loading sample data..."
	python manage.py loaddata fixtures/sample_data.json

dumpdata: ## Export data to fixtures
	@echo "💾 Exporting data..."
	python manage.py dumpdata --indent=2 > fixtures/current_data.json

backup-db: ## Backup database
	@echo "💾 Backing up database..."
	python manage.py dbbackup

restore-db: ## Restore database from backup
	@echo "🔄 Restoring database..."
	python manage.py dbrestore

# =============================================================================
# STATIC FILES
# =============================================================================
collectstatic: ## Collect static files
	@echo "📁 Collecting static files..."
	python manage.py collectstatic --noinput

compress: ## Compress static files
	@echo "🗜️  Compressing static files..."
	python manage.py compress

# =============================================================================
# USER MANAGEMENT
# =============================================================================
createsuperuser: ## Create superuser
	@echo "👤 Creating superuser..."
	python manage.py createsuperuser

create-demo-users: ## Create demo users and data
	@echo "👥 Creating demo users..."
	python manage.py create_demo_data

# =============================================================================
# DOCUMENTATION
# =============================================================================
docs: ## Generate documentation
	@echo "📚 Generating documentation..."
	cd docs && make html

docs-serve: ## Serve documentation locally
	@echo "🌐 Serving documentation..."
	cd docs/_build/html && python -m http.server 8080

# =============================================================================
# SECURITY
# =============================================================================
check-security: ## Run security checks
	@echo "🔒 Running security checks..."
	bandit -r apps/ config/
	safety check
	python manage.py check --deploy

audit: ## Security audit
	@echo "🕵️  Running security audit..."
	pip-audit

# =============================================================================
# DEPLOYMENT
# =============================================================================
deploy-staging: ## Deploy to staging
	@echo "🚀 Deploying to staging..."
	# Add your staging deployment commands here

deploy-prod: ## Deploy to production
	@echo "🚀 Deploying to production..."
	# Add your production deployment commands here

# =============================================================================
# CLEANUP
# =============================================================================
clean: ## Clean up temporary files
	@echo "🧹 Cleaning up..."
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type f -name "*~" -delete
	find . -type f -name ".DS_Store" -delete

clean-docker: ## Clean up Docker resources
	@echo "🐳 Cleaning Docker resources..."
	docker system prune -f
	docker volume prune -f

clean-all: ## Clean everything
	@echo "🧹 Deep cleaning..."
	make clean
	make clean-docker
	rm -rf htmlcov/
	rm -rf .coverage
	rm -rf .pytest_cache/
	rm -rf .mypy_cache/

# =============================================================================
# UTILITIES
# =============================================================================
show-urls: ## Show all URL patterns
	@echo "🔗 URL patterns..."
	python manage.py show_urls

check-migrations: ## Check for missing migrations
	@echo "🔍 Checking migrations..."
	python manage.py makemigrations --check --dry-run

graph-models: ## Generate model diagrams
	@echo "📊 Generating model diagrams..."
	python manage.py graph_models -a -o docs/models.png

# =============================================================================
# ENVIRONMENT INFO
# =============================================================================
info: ## Show environment information
	@echo "ℹ️  Environment Information:"
	@echo "Python: $(shell python --version)"
	@echo "Django: $(shell python -c 'import django; print(django.get_version())')"
	@echo "Virtual Env: $(VIRTUAL_ENV)"
	@echo "Database: $(shell python manage.py dbshell --version)"