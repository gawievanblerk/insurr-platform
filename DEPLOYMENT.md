# Insurr Platform - Deployment Guide

## GitHub Repository Setup

### 1. Create Repository
You'll need to create the repository on GitHub first:

1. Go to https://github.com/rozitech
2. Click "New repository"
3. Repository name: `insurr-platform`
4. Description: "ACORD-compliant multi-tenant South African funeral insurance platform"
5. Set to Private (recommended for insurance industry)
6. **DO NOT** initialize with README, .gitignore, or license (we already have these)
7. Click "Create repository"

### 2. Push to Remote
Once the repository is created, run these commands:

```bash
# Remove existing remote (if needed)
git remote remove origin

# Add the correct remote
git remote add origin https://github.com/rozitech/insurr-platform.git

# Push main branch
git push -u origin main

# Push develop branch
git push -u origin develop
```

## Gitflow Structure

### Branch Strategy
This project follows **Gitflow** branching model:

- **main**: Production-ready code
- **develop**: Integration branch for features
- **feature/**: Feature development branches
- **release/**: Release preparation branches  
- **hotfix/**: Emergency fixes for production

### Branch Naming Convention
- `feature/GVB.JIRA-123-feature-description`
- `bugfix/GVB.JIRA-456-bug-description`
- `hotfix/GVB.JIRA-789-hotfix-description`
- `release/v1.0.0`

### Workflow Examples

#### Feature Development
```bash
# Create feature branch from develop
git checkout develop
git pull origin develop
git checkout -b feature/GVB.JIRA-123-multi-tenant-setup

# Work on feature...
git add .
git commit -m "Add multi-tenant middleware functionality"

# Push feature branch
git push -u origin feature/GVB.JIRA-123-multi-tenant-setup

# Create Pull Request to develop branch
```

#### Bugfix
```bash
# Create bugfix branch from develop
git checkout develop
git pull origin develop
git checkout -b bugfix/GVB.JIRA-456-carrier-user-permissions

# Fix the bug...
git add .
git commit -m "Fix carrier user permission validation"

# Push and create PR
git push -u origin bugfix/GVB.JIRA-456-carrier-user-permissions
```

#### Hotfix (Emergency Production Fix)
```bash
# Create hotfix branch from main
git checkout main
git pull origin main
git checkout -b hotfix/GVB.JIRA-789-security-patch

# Apply the fix...
git add .
git commit -m "Security patch for authentication vulnerability"

# Push and create PR to BOTH main and develop
git push -u origin hotfix/GVB.JIRA-789-security-patch
```

#### Release Process
```bash
# Create release branch from develop
git checkout develop
git pull origin develop
git checkout -b release/v1.0.0

# Finalize release (version bumps, changelog, etc.)
git add .
git commit -m "Prepare release v1.0.0"

# Push release branch
git push -u origin release/v1.0.0

# Create PR to main for release
# After merge, tag the release
git checkout main
git pull origin main
git tag -a v1.0.0 -m "Release version 1.0.0"
git push origin v1.0.0

# Merge back to develop
git checkout develop
git merge main
git push origin develop
```

## Branch Protection Rules

### Recommended GitHub Branch Protection Settings

#### Main Branch Protection
- **Protect this branch**: ✅
- **Restrict pushes**: ✅
- **Require pull request reviews**: ✅
  - Required reviewers: 2
  - Dismiss stale reviews: ✅
  - Require review from code owners: ✅
- **Require status checks**: ✅
  - CI/CD pipeline must pass
  - Tests must pass
  - Security scans must pass
- **Require branches to be up to date**: ✅
- **Include administrators**: ✅

#### Develop Branch Protection  
- **Protect this branch**: ✅
- **Restrict pushes**: ✅
- **Require pull request reviews**: ✅
  - Required reviewers: 1
  - Dismiss stale reviews: ✅
- **Require status checks**: ✅
  - CI/CD pipeline must pass
  - Tests must pass

## CI/CD Pipeline Setup

### GitLab CI Integration
Add these environment variables to your GitLab CI/CD settings:

```yaml
# Database
DATABASE_URL: postgresql://user:password@postgres:5432/insurr_test
REDIS_URL: redis://redis:6379/0

# Security
SECRET_KEY: $CI_SECRET_KEY
DJANGO_SETTINGS_MODULE: config.settings.development

# Testing
COVERAGE_THRESHOLD: 80
PYTEST_ARGS: "--cov=apps --cov-report=xml --cov-report=html"

# Deployment
STAGING_HOST: $STAGING_HOST
PRODUCTION_HOST: $PRODUCTION_HOST
DOCKER_REGISTRY: $DOCKER_REGISTRY
```

### Recommended CI/CD Stages

1. **Lint & Format**
   - Python code formatting (black, isort)
   - Django template validation
   - YAML/JSON validation

2. **Security Scanning**
   - Dependency vulnerability scanning
   - SAST (Static Application Security Testing)
   - Secret detection

3. **Testing**
   - Unit tests
   - Integration tests
   - API tests
   - Database migration tests

4. **Build & Package**
   - Docker image build
   - Documentation generation
   - Asset compilation

5. **Deploy**
   - Staging deployment (auto from develop)
   - Production deployment (manual from main)
   - Database migrations
   - Health checks

## Environment Setup

### Development Environment
```bash
# Clone repository
git clone https://github.com/rozitech/insurr-platform.git
cd insurr-platform

# Setup development environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements/development.txt

# Setup database
python manage.py migrate
python manage.py createsuperuser

# Create sample data
python manage.py create_carrier "Test Carrier" "Test Carrier Ltd" "TEST123" "FSP123" \
  --address "123 Test St" --city "Cape Town" --province "Western Cape" \
  --postal-code "8001" --phone "+27-21-555-0123" --email "test@carrier.com" \
  --admin-username testcarrier --admin-email test@carrier.com --admin-password admin123 \
  --employee-id EMP001

# Run development server
python manage.py runserver
```

### Production Deployment
```bash
# Pull latest release
git checkout main
git pull origin main

# Build production image
docker build -f docker/production/Dockerfile -t insurr:latest .

# Deploy with docker-compose
docker-compose -f docker-compose.prod.yml up -d

# Run migrations
docker-compose exec web python manage.py migrate

# Collect static files
docker-compose exec web python manage.py collectstatic --noinput
```

## Security Considerations

### Secrets Management
- **Never commit secrets** to version control
- Use environment variables for all sensitive data
- Rotate API keys and passwords regularly
- Use separate credentials for each environment

### Code Review Requirements
- All changes require peer review
- Security-sensitive changes require security team review
- Database migrations require DBA review
- Infrastructure changes require DevOps review

### Compliance
- Follow POPI Act requirements for data handling
- Maintain FSCA compliance documentation
- Regular security audits and penetration testing
- Incident response procedures documented

## Support & Documentation

### Getting Help
- **Technical Issues**: Create GitHub issue with `bug` label
- **Feature Requests**: Create GitHub issue with `enhancement` label
- **Security Issues**: Email security@rozitech.com (do not create public issue)
- **Deployment Issues**: Contact DevOps team

### Documentation
- **API Documentation**: Available at `/api/docs/` in running application
- **Technical Architecture**: See `docs/ARCHITECTURE.md`
- **Getting Started**: See `docs/GETTING_STARTED.md`
- **Compliance**: See `docs/SA_COMPLIANCE_SPEC.md`

---

**Remember**: This is an insurance platform handling sensitive financial data. Always prioritize security and compliance in all development and deployment activities.