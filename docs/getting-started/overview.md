# Platform Overview

Welcome to the Insurr Platform - a comprehensive, ACORD-compliant multi-tenant funeral insurance system designed specifically for the South African market. This guide will help you understand the platform's architecture, user roles, and how to get started.

## What is Insurr Platform?

Insurr Platform is an enterprise-grade Django web application that implements a complete funeral insurance ecosystem with the following key characteristics:

### 🏗️ Multi-Tenant Architecture
- **Schema-based isolation**: Each tenant operates in completely isolated database schemas
- **Scalable design**: Unlimited tenants and users per system
- **Cross-tenant management**: Carriers can manage multiple intermediary tenants
- **Data security**: Complete separation of tenant data with no cross-contamination

### 🏢 ACORD Industry Structure
The platform implements standard insurance industry hierarchy:

```mermaid
graph TD
    A[Insurance Carrier] --> B[Broker]
    A --> C[Insurance Agent]
    A --> D[Managing General Agent]
    A --> E[Wholesaler]
    B --> F[Policies & Clients]
    C --> G[Policies & Clients]
    D --> H[Policies & Clients]
    E --> I[Policies & Clients]
```

### 🇿🇦 South African Compliance
- **FSCA Licensed**: Full Financial Sector Conduct Authority compliance
- **FICA Implementation**: Complete Know Your Customer workflows
- **POPI Act**: Data protection and privacy rights management
- **TCF Framework**: Treating Customers Fairly outcomes measurement

## Platform Architecture

### System Components

```mermaid
graph LR
    A[Web Browser] --> B[Load Balancer]
    B --> C[Django Web Server]
    C --> D[PostgreSQL Database]
    C --> E[Redis Cache]
    C --> F[Celery Workers]
    C --> G[Document Storage]
    F --> H[Background Tasks]
```

### Database Schema Design

=== "Public Schema"
    Contains system-wide data:
    
    - User accounts and authentication
    - Carrier information
    - Tenant configurations
    - System settings
    - Audit logs

=== "Tenant Schemas"
    Each tenant has dedicated schema:
    
    - Policies and policyholders
    - Claims and documents
    - Intermediary-specific data
    - Commission records
    - Client information

### User Hierarchy

<div class="process-step">
  <div class="process-step-number">1</div>
  <div class="process-step-content">
    <strong>Super Admin</strong> <span class="user-role role-super-admin">SUPER ADMIN</span><br>
    System-wide access. Can create carriers, tenants, and manage all users across the platform.
  </div>
</div>

<div class="process-step">
  <div class="process-step-number">2</div>
  <div class="process-step-content">
    <strong>Carrier Users</strong> <span class="user-role role-carrier">CARRIER</span><br>
    Cross-tenant access. Can manage all intermediary tenants, set premiums, approve policies, and handle claims.
  </div>
</div>

<div class="process-step">
  <div class="process-step-number">3</div>
  <div class="process-step-content">
    <strong>Intermediary Representatives</strong> <span class="user-role role-intermediary">INTERMEDIARY</span><br>
    Tenant-specific access. Can manage clients and policies within their own organization only.
  </div>
</div>

<div class="process-step">
  <div class="process-step-number">4</div>
  <div class="process-step-content">
    <strong>Tenant Admins</strong> <span class="user-role role-admin">TENANT ADMIN</span><br>
    Administrative access within their tenant. Can manage users and basic settings for their organization.
  </div>
</div>

## Core Features

### Policy Management
- **Product Configuration**: Flexible funeral insurance products (R5,000 - R100,000)
- **Underwriting Rules**: Simplified underwriting with 10 health questions
- **Waiting Periods**: 6-month natural death, immediate accidental death
- **Premium Calculations**: Age, gender, smoking status, and coverage amount factors

### Claims Processing
- **Digital Submission**: Online claims with document upload
- **Workflow Management**: Automated routing and approval processes
- **Document Verification**: OCR and automated document processing
- **SARB Integration**: Death certificate verification and reporting

### FICA Compliance
- **KYC Workflows**: Automated Know Your Customer processes
- **Document Management**: Digital document capture and verification
- **Risk Assessment**: Automated risk scoring and monitoring
- **Ongoing Monitoring**: Continuous compliance checking and alerts

### Commission Management
- **Automatic Calculations**: Real-time commission computation
- **Multi-level Structures**: Support for complex commission hierarchies
- **Payment Processing**: Automated commission payments and statements
- **Reporting**: Detailed commission reports and analytics

## Supported Business Models

### Insurance Carriers
- **Multi-tenant oversight**: Manage multiple intermediary tenants
- **Product management**: Configure and price insurance products
- **Risk management**: Underwriting rules and claim processing
- **Regulatory compliance**: FSCA reporting and audit trails

### Insurance Brokers
- **Client management**: Comprehensive customer relationship management
- **Quote generation**: Instant quotes across multiple carriers (future)
- **Policy administration**: Full policy lifecycle management
- **Commission tracking**: Real-time commission monitoring

### Insurance Agents
- **Sales management**: Lead tracking and conversion tools
- **Simple policy creation**: Streamlined new business processes
- **Customer service**: Policy servicing and claims assistance
- **Performance tracking**: Sales metrics and targets

### Managing General Agents (MGAs)
- **Delegated authority**: Bind coverage on behalf of carriers
- **Territory management**: Geographic and product line authority
- **Sub-agent management**: Manage networks of agents
- **Advanced reporting**: Comprehensive business intelligence

## Technical Specifications

### System Requirements
- **Operating System**: Linux, macOS, or Windows
- **Python**: 3.10 or higher
- **Database**: PostgreSQL 14 or higher
- **Cache/Queue**: Redis 6 or higher
- **Memory**: Minimum 4GB RAM (8GB recommended)
- **Storage**: 50GB minimum for base installation

### Browser Support
- **Chrome**: Version 90+
- **Firefox**: Version 88+
- **Safari**: Version 14+
- **Edge**: Version 90+

### Security Features
- **Authentication**: Multi-factor authentication support
- **Authorization**: Role-based access control (RBAC)
- **Encryption**: Data encryption at rest and in transit
- **Audit Logging**: Comprehensive activity tracking
- **Session Management**: Secure session handling with timeout controls

## Regulatory Compliance

### FSCA Compliance <span class="status-badge status-compliant">COMPLIANT</span>
- Licensed FSP operations
- Market conduct requirements
- Consumer protection measures
- Regular regulatory reporting

### FICA Implementation <span class="status-badge status-compliant">COMPLIANT</span>
- Customer identification and verification
- Record keeping requirements
- Ongoing monitoring procedures
- Suspicious transaction reporting

### POPI Act Compliance <span class="status-badge status-compliant">COMPLIANT</span>
- Data subject consent management
- Privacy policy implementation
- Data breach notification procedures
- Information regulator compliance

### TCF Framework <span class="status-badge status-compliant">COMPLIANT</span>
- Outcome-based monitoring
- Customer communication standards
- Product suitability assessments
- Complaint handling procedures

## Next Steps

Now that you understand the platform overview, proceed to:

1. **[System Requirements](requirements.md)** - Check technical prerequisites
2. **[Account Setup](account-setup.md)** - Create and configure your account
3. **[First Login](first-login.md)** - Complete your initial login and setup

!!! tip "Need Help?"
    If you have questions about any aspect of the platform, check our [FAQ section](../faq/general.md) or [contact support](../troubleshooting/contact-support.md).

---

**Next**: [System Requirements →](requirements.md)