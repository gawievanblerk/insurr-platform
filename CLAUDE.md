# CLAUDE.md - Insurr Project

This file provides guidance to Claude Code when working with this Django insurance portal project.

## Project Overview
This is a South African regulatory compliant Django-based funeral insurance platform demonstrating enterprise-level Python/Django development skills. The project implements a real-world funeral insurance system for the SA market, combining ACORD standards with full FSCA, FICA, POPI Act, and TCF compliance. Features include RSA ID validation, debit order collections, multi-language support, and specialized SA funeral insurance products.

## Project Structure
```
insurr-platform/
├── config/                 # Django project configuration
├── apps/                   # Django applications
│   ├── accounts/           # User management and authentication
│   ├── policies/           # Policy management
│   ├── claims/             # Claims processing
│   ├── documents/          # Document management
│   ├── payments/           # Payment processing
│   ├── reports/            # Reporting system
│   └── notifications/      # Notification system
├── core/                   # Shared utilities and base classes
├── services/               # Business logic services
├── static/                 # Static files
├── media/                  # User uploaded files
├── templates/              # Django templates
├── tests/                  # Test files
├── docs/                   # Documentation
└── requirements/           # Python dependencies
```

## Key Technologies
- **Backend:** Django 4.2+, Python 3.10+
- **Database:** PostgreSQL 14+
- **Cache/Queue:** Redis 6+, Celery 5+
- **Storage:** Local filesystem (dev), S3 (production)
- **Frontend:** Django Templates + HTMX (or optional React)
- **Containerization:** Docker & Docker Compose
- **API:** Django REST Framework

## Development Phases
This project follows an 8-phase development approach:
1. **Foundation** - Project setup, Docker, base models
2. **User Management** - Authentication, permissions, user flows  
3. **Policy Module** - Core business logic, calculations
4. **Claims Processing** - Workflow management, document handling
5. **Payment Processing** - Gateway integration, transactions
6. **Document Management** - Upload, OCR, search, storage
7. **Advanced Features** - Notifications, analytics, reports
8. **Optimization** - Performance, security, deployment

## Learning Objectives
- Master Django's advanced features (custom user models, managers, middleware)
- Implement enterprise design patterns (Repository, Strategy, Factory)
- Build scalable microservices architecture
- Practice security best practices
- Gain experience with async processing (Celery)
- Learn performance optimization techniques
- Understand Docker containerization and deployment

## Key Models
- **SAFuneralPolicyHolder** - FICA compliant with RSA ID validation and POPI consent
- **SAFuneralPolicy** - SA funeral insurance with waiting periods and TCF compliance
- **SAHealthQuestionnaire** - SA-specific health questions (10 standard questions)
- **SAFuneralBeneficiary** - SA beneficiary with RSA ID and banking details
- **SAPaymentMethod** - Debit orders, cash, EFT and mobile payment methods
- **Claim** - Claims processing with SA death certificate requirements
- **Document** - FICA document management with POPI compliance
- **Transaction** - ZAR transactions with SARB reporting

## Business Logic Examples
- SA-compliant premium calculations in ZAR with age/gender/tobacco factors
- RSA ID number validation with check digit verification
- FICA KYC workflow with document verification and 5-year review cycles
- SA funeral insurance waiting periods (6 months natural, immediate accidental)
- Debit order mandate management with DebiCheck integration
- POPI Act consent management and data subject rights
- TCF outcome measurement and reporting
- Multi-language policy documentation (11 SA official languages)
- Cash payment collection point management
- FSCA regulatory return generation

## Testing Strategy
- Unit tests for models and business logic
- Integration tests for APIs and workflows
- Load testing with Locust
- Security testing for authentication and authorization

## Development Commands
```bash
# Setup
make setup                  # Initial project setup
make migrate               # Run database migrations
make test                  # Run test suite
make lint                  # Code quality checks

# Development
make runserver             # Start development server
make celery                # Start Celery workers
make shell                 # Django shell

# Docker
docker-compose up          # Start all services
docker-compose down        # Stop all services
```

## Security Considerations
- Custom authentication backends
- Two-factor authentication (TOTP)
- JWT token authentication for API
- Comprehensive audit logging
- Rate limiting and throttling
- SQL injection prevention
- XSS protection
- CSRF protection

## Performance Features
- Database query optimization
- Redis caching strategies  
- Async task processing
- Optimized database indexes
- Connection pooling
- Static file optimization

## Documentation
- Full API documentation with OpenAPI/Swagger
- Comprehensive README with setup instructions
- Architecture decision records (ADRs)
- Deployment guides
- Contributing guidelines

## Portfolio Value
This project demonstrates:
- Enterprise Django application development
- Complex business logic implementation
- Scalable architecture design
- Security best practices
- Performance optimization
- Testing methodologies
- DevOps practices
- API design and documentation

## Current Status
- **Phase:** South African Regulatory Compliance Implementation
- **Completed:** SA compliance specification, regulatory compliant Django models
- **Next Steps:** Implement FICA integration, debit order processing, FSCA reporting
- **Priority:** Build SA-compliant KYC workflow and regulatory reporting systems

## Notes for Claude
- This is a learning project to demonstrate Django expertise
- Focus on best practices and enterprise patterns
- Include comprehensive documentation and comments
- Prioritize code quality and maintainability
- Make realistic business calculations and workflows
- Include proper error handling and validation
- Follow Django conventions and PEP 8 style guide