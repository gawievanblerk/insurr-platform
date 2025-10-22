# Insurr Platform User Manual

Welcome to the comprehensive user manual for the **Insurr Platform** - an ACORD-compliant, multi-tenant South African funeral insurance system that combines enterprise-grade functionality with full regulatory compliance.

## What is Insurr Platform?

Insurr is a sophisticated Django-based funeral insurance platform specifically designed for the South African market. It implements:

- **Multi-tenant architecture** with complete data isolation
- **ACORD industry standards** for insurance operations
- **Full SA regulatory compliance** (FSCA, FICA, POPI Act, TCF)
- **Carrier-Intermediary hierarchy** supporting the entire insurance value chain

## Platform Architecture

=== "Multi-Tenant Design"
    - **Schema-based isolation**: Each tenant operates in its own database schema
    - **Cross-tenant management**: Carriers can oversee all intermediary operations
    - **Scalable architecture**: Support unlimited tenants and users
    - **Data security**: Complete isolation between tenant data

=== "ACORD Compliance"
    - **Insurance Carriers**: Multi-tenant oversight and management
    - **Intermediaries**: Brokers, Agents, and MGAs with tenant-specific access
    - **Commission structures**: Configurable rates and automatic calculations
    - **Regulatory reporting**: Automated FSCA and industry reporting

=== "SA Regulatory Framework"
    - **FSCA Licensed**: Full Financial Sector Conduct Authority compliance
    - **FICA Integration**: Complete Know Your Customer workflows
    - **POPI Act**: Data protection and privacy compliance
    - **TCF Framework**: Treating Customers Fairly implementation

## User Roles and Access Levels

### Super Admin <span class="user-role role-super-admin">SUPER ADMIN</span>
- **Scope**: System-wide access and management
- **Capabilities**: 
  - Create and manage carriers and tenants
  - System configuration and monitoring
  - User administration across all levels
  - Audit log access and compliance reporting

### Carrier Users <span class="user-role role-carrier">CARRIER</span>
- **Scope**: Cross-tenant access to all intermediaries
- **Capabilities**:
  - Premium setting and policy approval
  - Claims processing and management
  - Intermediary oversight and commission management
  - Financial reporting and regulatory compliance

### Intermediary Users <span class="user-role role-intermediary">INTERMEDIARY</span>
- **Scope**: Tenant-specific access (own organization only)
- **Capabilities**:
  - Client management and policy creation
  - Quote generation and binding
  - Claims submission and tracking
  - Commission tracking and reporting

### Regular Users <span class="user-role role-admin">TENANT ADMIN</span>
- **Scope**: Tenant administrative functions
- **Capabilities**:
  - User management within tenant
  - Basic reporting and administration
  - Tenant-specific configuration

## Quick Navigation

### 🚀 Getting Started
New to Insurr Platform? Start here to understand the system requirements, set up your account, and complete your first login.

[Get Started →](getting-started/overview.md){ .md-button .md-button--primary }

### 👥 User Guides
Detailed guides for each user type with step-by-step instructions and best practices.

=== "Super Admin"
    [Super Admin Guide →](user-guides/super-admin/dashboard.md)
    
    Complete system administration including tenant management, carrier setup, and system monitoring.

=== "Carrier Users"
    [Carrier User Guide →](user-guides/carrier/dashboard.md)
    
    Multi-tenant oversight, premium management, policy approval, and intermediary management.

=== "Intermediary Users" 
    [Intermediary User Guide →](user-guides/intermediary/dashboard.md)
    
    Client management, policy creation, claims submission, and commission tracking.

=== "Regular Users"
    [Regular User Guide →](user-guides/regular/dashboard.md)
    
    Basic tenant administration, user management, and reporting functions.

### 🏢 Business Processes
Understanding the complete insurance workflow from quote to claim.

[Business Processes →](business-processes/policy-lifecycle.md){ .md-button }

### 🇿🇦 South African Compliance
Comprehensive guidance on SA regulatory requirements and implementation.

[Compliance Guide →](compliance/fsca-requirements.md){ .md-button }

### 🔧 API Documentation
Technical integration guides for developers and system integrators.

[API Docs →](api/authentication.md){ .md-button }

### ❓ Support & Troubleshooting
Solutions to common issues and guidance on getting help.

[Get Help →](troubleshooting/common-issues.md){ .md-button }

## Compliance Indicators

<div class="compliance-checklist">
  <ul>
    <li>FSCA Licensed FSP with full market conduct compliance</li>
    <li>FICA KYC implementation with RSA ID validation</li>
    <li>POPI Act data protection and consent management</li>
    <li>TCF Framework outcomes measurement and reporting</li>
    <li>Automated regulatory returns and audit trails</li>
  </ul>
</div>

## Platform Features Highlights

!!! info "Multi-Tenant Architecture"
    Complete data isolation with schema-based tenancy. Each intermediary operates in their own secure environment while carriers maintain oversight across all tenants.

!!! fica "FICA Compliance"
    Built-in Know Your Customer workflows with RSA ID validation, document verification, and automated compliance monitoring.

!!! popi "POPI Act Compliance"
    Comprehensive data protection with consent management, data subject rights, and privacy impact assessments.

!!! fsca "FSCA Requirements"
    Licensed FSP operations with full market conduct compliance, regulatory reporting, and audit trail maintenance.

## Support Information

- **Platform Version**: 1.0.0 <span class="status-badge status-active">Production</span>
- **Documentation Updated**: {{ git_revision_date_localized }}
- **Technical Support**: [Contact Support](troubleshooting/contact-support.md)
- **User Community**: [GitHub Discussions](https://github.com/rozitech/insurr-platform/discussions)

---

!!! tip "Getting Help"
    New users should start with the [Getting Started](getting-started/overview.md) guide. For specific issues, check our [Troubleshooting](troubleshooting/common-issues.md) section or [contact support](troubleshooting/contact-support.md).

**Ready to get started?** Choose your user type above and dive into the comprehensive guides tailored for your role in the Insurr Platform ecosystem.