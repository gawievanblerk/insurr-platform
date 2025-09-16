# Getting Started with Insurr

This guide will help you set up the Insurr development environment and start contributing to the project.

## Prerequisites

Before you begin, ensure you have the following installed on your system:

### Required Software

1. **Python 3.10 or higher**
   ```bash
   python --version  # Should show 3.10.x or higher
   ```

2. **Docker and Docker Compose**
   ```bash
   docker --version
   docker-compose --version
   ```

3. **Git**
   ```bash
   git --version
   ```

### Recommended Tools

1. **Visual Studio Code** with Python extensions
2. **Postman** or **Insomnia** for API testing
3. **pgAdmin** or **DBeaver** for database management

## Quick Start (Docker - Recommended)

The fastest way to get started is using Docker. This method requires minimal setup and ensures consistency across different environments.

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/insurr.git
cd insurr
```

### 2. Environment Setup

```bash
# Copy the example environment file
cp .env.example .env

# Edit the environment file with your preferred settings
nano .env  # or your preferred editor
```

### 3. Start the Services

```bash
# Build and start all services
docker-compose up -d

# Check service status
docker-compose ps
```

### 4. Initialize the Database

```bash
# Run migrations
docker-compose exec web python manage.py migrate

# Create a superuser account
docker-compose exec web python manage.py createsuperuser

# Load sample data (optional)
docker-compose exec web python manage.py loaddata fixtures/sample_data.json
```

### 5. Access the Application

- **Main Application**: http://localhost:8000
- **Admin Interface**: http://localhost:8000/admin
- **API Documentation**: http://localhost:8000/api/docs/
- **Flower (Celery Monitor)**: http://localhost:5555
- **Mailhog (Email Testing)**: http://localhost:8025

## Local Development Setup

If you prefer to run the application locally without Docker, follow these steps:

### 1. Clone and Setup Virtual Environment

```bash
# Clone the repository
git clone https://github.com/yourusername/insurr.git
cd insurr

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate
```

### 2. Install Dependencies

```bash
# Upgrade pip
pip install --upgrade pip

# Install development dependencies
pip install -r requirements/development.txt
```

### 3. Database Setup

You'll need PostgreSQL and Redis running locally:

```bash
# Install PostgreSQL (macOS with Homebrew)
brew install postgresql
brew services start postgresql

# Install Redis (macOS with Homebrew)
brew install redis
brew services start redis

# Create database
createdb insurr
```

### 4. Environment Configuration

```bash
# Copy and edit environment file
cp .env.example .env

# Update database settings in .env
DATABASE_URL=postgresql://username:password@localhost:5432/insurr
REDIS_URL=redis://localhost:6379/0
```

### 5. Initialize Application

```bash
# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic

# Load sample data (optional)
python manage.py loaddata fixtures/sample_data.json
```

### 6. Start Services

You'll need multiple terminal windows/tabs:

```bash
# Terminal 1: Django development server
python manage.py runserver

# Terminal 2: Celery worker
celery -A config worker -l info

# Terminal 3: Celery beat (periodic tasks)
celery -A config beat -l info
```

## Development Workflow

### Using Make Commands

The project includes a Makefile with common development tasks:

```bash
# Show available commands
make help

# Setup project (first time)
make setup

# Install dependencies
make install

# Run tests
make test

# Code quality checks
make lint

# Format code
make format

# Start development server
make runserver

# Start Celery worker
make celery
```

### Project Structure Overview

```
insurr/
├── apps/                   # Django applications
│   ├── accounts/          # User management
│   ├── policies/          # Policy management
│   ├── claims/            # Claims processing
│   ├── documents/         # Document management
│   ├── payments/          # Payment processing
│   └── reports/           # Reporting
├── config/                # Django settings
├── core/                  # Shared utilities
├── services/              # Business logic
├── static/               # Static files
├── media/                # User uploads
├── templates/            # HTML templates
├── tests/                # Test files
└── docs/                 # Documentation
```

## Development Guidelines

### Code Style

We follow PEP 8 and use automated tools to maintain code quality:

```bash
# Format code with Black
black .

# Sort imports with isort
isort .

# Lint with flake8
flake8 .

# Type checking with mypy
mypy .
```

### Testing

We aim for high test coverage across all applications:

```bash
# Run all tests
python manage.py test

# Run specific app tests
python manage.py test apps.policies

# Run with coverage
coverage run --source='.' manage.py test
coverage report
coverage html  # Generate HTML report
```

### Git Workflow

1. **Create feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make changes and commit**
   ```bash
   git add .
   git commit -m "Add your feature description"
   ```

3. **Run tests and linting**
   ```bash
   make test
   make lint
   ```

4. **Push and create PR**
   ```bash
   git push origin feature/your-feature-name
   # Create Pull Request on GitHub
   ```

## Common Tasks

### Creating a New Django App

```bash
# Create new app
python manage.py startapp newapp apps/newapp

# Add to INSTALLED_APPS in settings
# Create migrations
python manage.py makemigrations newapp
python manage.py migrate
```

### Adding New Dependencies

```bash
# Add to appropriate requirements file
echo "new-package==1.0.0" >> requirements/base.txt

# Install in development
pip install new-package

# Update requirements if using pip-tools
pip-compile requirements/base.in
```

### Database Operations

```bash
# Create new migration
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Reset database (CAUTION: Destroys data)
python manage.py flush

# Database shell
python manage.py dbshell

# Django shell
python manage.py shell
```

### Working with Fixtures

```bash
# Load data from fixtures
python manage.py loaddata fixtures/sample_data.json

# Create fixture from current data
python manage.py dumpdata --indent=2 > fixtures/current_data.json

# Load specific model data
python manage.py dumpdata apps.policies.Policy --indent=2 > fixtures/policies.json
```

## Troubleshooting

### Common Issues

1. **Port already in use**
   ```bash
   # Find process using port 8000
   lsof -i :8000
   # Kill process
   kill -9 <PID>
   ```

2. **Database connection errors**
   ```bash
   # Check if PostgreSQL is running
   brew services list | grep postgresql
   # Start if not running
   brew services start postgresql
   ```

3. **Redis connection errors**
   ```bash
   # Check if Redis is running
   redis-cli ping
   # Should return PONG
   ```

4. **Permission errors on Docker**
   ```bash
   # Fix file permissions
   sudo chown -R $USER:$USER .
   ```

5. **Migration conflicts**
   ```bash
   # Reset migrations (development only)
   find . -path "*/migrations/*.py" -not -name "__init__.py" -delete
   find . -path "*/migrations/*.pyc" -delete
   python manage.py makemigrations
   python manage.py migrate
   ```

### Getting Help

1. **Check the logs**
   ```bash
   # Docker logs
   docker-compose logs web
   docker-compose logs celery
   
   # Local logs
   tail -f logs/django.log
   ```

2. **Django shell for debugging**
   ```bash
   python manage.py shell
   ```

3. **Database inspection**
   ```bash
   python manage.py dbshell
   \dt  # List tables
   \d table_name  # Describe table
   ```

## Next Steps

Once you have the development environment running:

1. **Explore the Admin Interface**
   - Go to http://localhost:8000/admin
   - Login with your superuser account
   - Explore the different models and data

2. **Check the API Documentation**
   - Visit http://localhost:8000/api/docs/
   - Try out different API endpoints
   - Understand the data structures

3. **Run the Test Suite**
   ```bash
   make test
   ```

4. **Read the Architecture Documentation**
   - Review `docs/ARCHITECTURE.md`
   - Understand the system design
   - Learn about the different components

5. **Start Contributing**
   - Pick an issue from the project board
   - Create a feature branch
   - Implement your changes
   - Submit a pull request

## Additional Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Celery Documentation](https://docs.celeryproject.org/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Docker Documentation](https://docs.docker.com/)

## Support

If you encounter any issues or have questions:

1. Check the [troubleshooting section](#troubleshooting)
2. Search [existing issues](https://github.com/yourusername/insurr/issues)
3. Create a [new issue](https://github.com/yourusername/insurr/issues/new)
4. Join our [Discord community](https://discord.gg/your-invite)

Welcome to the Insurr project! Happy coding! 🚀