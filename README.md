# Insurr - ACORD-Compliant Multi-Tenant Insurance Platform

A comprehensive Django-based funeral insurance platform built for the South African market, combining ACORD Life & Annuity standards with full SA regulatory compliance (FSCA, FICA, POPI). Features enterprise-grade multi-tenancy with carrier-intermediary hierarchy, enabling insurance carriers to manage multiple broker/agent tenants while maintaining complete data isolation.

## 🏢 Project Overview

This project implements a South African funeral insurance platform with full regulatory compliance, featuring:

### 🏗️ **Multi-Tenant Architecture**
- **Schema-Based Isolation** - Each tenant gets its own database schema
- **ACORD Industry Structure** - Proper Carrier-Intermediary hierarchy
- **Cross-Tenant Management** - Carrier users can manage all intermediary tenants
- **Tenant-Specific Access** - Intermediaries can only access their own data

### 🏢 **ACORD Insurance Hierarchy**
- **Insurance Carriers** - Cross-tenant oversight, premium setting, claims management
- **Intermediaries** - Brokers, Agents, MGAs with tenant-specific operations
- **Role-Based Permissions** - Granular access control by user type
- **Commission Management** - Configurable rates per intermediary type

### 🇿🇦 **South African Compliance**
- **FSCA Compliance** - Licensed FSP with full market conduct compliance
- **FICA Integration** - Complete KYC with RSA ID validation and document verification
- **POPI Act Compliance** - Full data protection with consent management
- **TCF Framework** - Treating Customers Fairly implementation and reporting

### 💼 **Insurance Features**
- **Funeral Insurance Specialization** - R5,000-R100,000 death benefits with 6-month waiting periods
- **SA-Specific Features** - RSA ID validation, 9 provinces, 11 official languages
- **Payment Methods** - Debit orders, cash payments, EFT, mobile money
- **Simplified Underwriting** - 10 health questions, instant decisions
- **Multi-Language Support** - All 11 SA official languages supported

## 🚀 Key Features

### South African Compliance
- ✅ **FSCA Compliance** - Licensed FSP with full market conduct compliance
- ✅ **FICA Integration** - Complete KYC with RSA ID validation and document verification
- ✅ **POPI Act Compliance** - Full data protection with consent management
- ✅ **TCF Framework** - Treating Customers Fairly implementation and reporting

### SA Funeral Insurance Features

- ✅ **SA Coverage Amounts** - R5,000 to R100,000 death benefits
- ✅ **Waiting Periods** - 6 months natural death, immediate accidental
- ✅ **Age Range** - 18-75 years with simplified underwriting
- ✅ **Debit Order Collections** - DebiCheck mandates with all major SA banks
- ✅ **Cash Payments** - Collection points for unbanked customers
- ✅ **Custom User Authentication** - Multi-factor auth, policy-based login
- ✅ **Complex Business Logic** - Insurance calculations, actuarial formulas
- ✅ **Document Processing** - OCR, auto-classification, full-text search
- ✅ **Payment Processing** - Gateway integration, recurring payments
- ✅ **Real-time Notifications** - WebSocket-based updates
- ✅ **RESTful API** - Comprehensive API with OpenAPI documentation
- ✅ **Async Processing** - Celery for background tasks
- ✅ **Comprehensive Testing** - Unit, integration, and load tests
- ✅ **Docker Support** - Full containerization for development and production

## 🛠 Technology Stack

### Backend
- **Django 4.2+** - Web framework
- **Python 3.10+** - Programming language
- **PostgreSQL 14+** - Primary database
- **Redis 6+** - Cache and message broker
- **Celery 5+** - Async task processing

### Frontend
- **Django Templates** - Server-side rendering
- **HTMX** - Modern interactivity
- **Tailwind CSS** - Utility-first styling
- **Optional React** - SPA components

### DevOps
- **Docker** - Containerization
- **Docker Compose** - Multi-service orchestration
- **GitHub Actions** - CI/CD pipeline
- **Prometheus + Grafana** - Monitoring

## 📋 Prerequisites

- **Python 3.10+**
- **Docker & Docker Compose**
- **PostgreSQL 14+** (or use Docker)
- **Redis 6+** (or use Docker)
- **Git**

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/insurr.git
cd insurr
```

### 2. Environment Setup
```bash
# Copy environment variables
cp .env.example .env

# Edit .env with your settings
vim .env
```

### 3. Docker Setup (Recommended)
```bash
# Start all services
docker-compose up -d

# Run migrations
docker-compose exec web python manage.py migrate

# Create superuser
docker-compose exec web python manage.py createsuperuser

# Load sample data
docker-compose exec web python manage.py loaddata fixtures/sample_data.json
```

### 4. Local Development Setup
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\\Scripts\\activate

# Install dependencies
pip install -r requirements/development.txt

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Start development server
python manage.py runserver
```

### 5. Start Background Workers
```bash
# In separate terminals:
celery -A config worker -l info
celery -A config beat -l info
```

## 📚 Project Structure

```
insurr/
├── config/                 # Django project configuration
│   ├── settings/
│   │   ├── base.py
│   │   ├── development.py
│   │   ├── staging.py
│   │   └── production.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── apps/
│   ├── accounts/           # User management and authentication
│   ├── policies/           # Policy management
│   ├── claims/             # Claims processing
│   ├── documents/          # Document management
│   ├── payments/           # Payment processing
│   ├── reports/            # Reporting system
│   └── notifications/      # Notification system
├── core/                   # Shared utilities and base classes
├── services/               # Business logic services
├── static/                 # Static files (CSS, JS, images)
├── media/                  # User uploaded files
├── templates/              # Django templates
├── tests/                  # Test files
├── docs/                   # Documentation
├── requirements/           # Python dependencies
├── docker/                 # Docker configuration
├── scripts/                # Management scripts
├── .env.example           # Environment variables template
├── docker-compose.yml     # Docker services configuration
├── Makefile              # Development commands
└── manage.py             # Django management script
```

## 🧪 Testing

### Run Tests
```bash
# All tests
python manage.py test

# Specific app tests
python manage.py test apps.policies

# With coverage
coverage run --source='.' manage.py test
coverage report
coverage html  # Generate HTML report
```

### Load Testing
```bash
# Install locust
pip install locust

# Run load tests
locust -f tests/load_test.py --host=http://localhost:8000
```

## 📖 API Documentation

- **Swagger UI**: http://localhost:8000/api/docs/
- **ReDoc**: http://localhost:8000/api/redoc/
- **API Schema**: http://localhost:8000/api/schema/

### Sample API Endpoints
```
GET    /api/v1/policies/               # List user policies
GET    /api/v1/policies/{id}/          # Policy details
POST   /api/v1/claims/submit/          # Submit new claim
GET    /api/v1/claims/{id}/status/     # Check claim status
POST   /api/v1/payments/initiate/      # Initiate payment
GET    /api/v1/documents/              # List documents
```

## 🔧 Development Commands

### Using Make
```bash
make setup          # Initial project setup
make test           # Run tests
make lint           # Code quality checks
make format         # Auto-format code
make migrate        # Run migrations
make runserver      # Start development server
make celery         # Start Celery worker
make shell          # Django shell
make clean          # Clean up temp files
```

### Using Django Management
```bash
# Database
python manage.py makemigrations
python manage.py migrate
python manage.py dbshell

# Users
python manage.py createsuperuser
python manage.py changepassword username

# Data
python manage.py loaddata fixtures/sample_data.json
python manage.py dumpdata app.model > fixtures/data.json

# Development
python manage.py runserver
python manage.py shell
python manage.py collectstatic
```

## 🔐 Security Features

- **Custom Authentication Backend** - Policy number + ID number login
- **Two-Factor Authentication** - TOTP support
- **JWT Token Authentication** - For API access
- **Role-Based Access Control** - Granular permissions
- **Audit Logging** - Track all user actions
- **Rate Limiting** - API throttling
- **CSRF Protection** - Built-in Django protection
- **XSS Prevention** - Template auto-escaping
- **SQL Injection Prevention** - ORM usage

## 🚀 Deployment

### Production Deployment
```bash
# Build production image
docker build -f docker/production/Dockerfile -t insurr:latest .

# Deploy with docker-compose
docker-compose -f docker-compose.prod.yml up -d

# Run migrations
docker-compose -f docker-compose.prod.yml exec web python manage.py migrate

# Collect static files
docker-compose -f docker-compose.prod.yml exec web python manage.py collectstatic
```

### Environment Variables
Key environment variables (see `.env.example`):

```bash
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/insurr_sa
REDIS_URL=redis://localhost:6379/0

# Security
SECRET_KEY=your-secret-key
DEBUG=False
ALLOWED_HOSTS=localhost,127.0.0.1,yourdomain.com

# Email
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password

# Storage (Production)
AWS_ACCESS_KEY_ID=your-aws-key
AWS_SECRET_ACCESS_KEY=your-aws-secret
AWS_STORAGE_BUCKET_NAME=your-bucket-name

# External Services
PAYGATE_ID=your-paygate-id
PAYGATE_SECRET=your-paygate-secret
```

## 📊 Monitoring

### Health Checks
- **Application Health**: `/health/`
- **Database Health**: `/health/db/`
- **Cache Health**: `/health/cache/`

### Metrics
- **Prometheus**: http://localhost:9090
- **Grafana**: http://localhost:3000

## 🤝 Contributing

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/your-feature`
3. **Write tests** for your changes
4. **Run tests**: `make test`
5. **Check code quality**: `make lint`
6. **Commit changes**: `git commit -am 'Add your feature'`
7. **Push to branch**: `git push origin feature/your-feature`
8. **Create Pull Request**

### Code Standards
- **Follow PEP 8** style guide
- **Write docstrings** for all functions/classes
- **Add type hints** where appropriate
- **Maintain test coverage** above 80%
- **Update documentation** for new features

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Django Community** - For the amazing framework
- **Insurance Industry** - For domain knowledge inspiration
- **Open Source Contributors** - For the tools and libraries used

## 📞 Support

- **Documentation**: [docs/](docs/)
- **Issues**: [GitHub Issues](https://github.com/yourusername/insurr/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/insurr/discussions)

---

**Built with ❤️ using Django and Python**