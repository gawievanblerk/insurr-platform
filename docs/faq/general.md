# General FAQ

Common questions and answers about the Insurr Platform functionality, features, and usage.

## Platform Overview

### What is the Insurr Platform?

Insurr Platform is a comprehensive, ACORD-compliant multi-tenant funeral insurance system designed specifically for the South African market. It combines enterprise-grade functionality with full regulatory compliance (FSCA, FICA, POPI Act, TCF) to support the entire insurance value chain from carriers to intermediaries.

### Who can use the Insurr Platform?

The platform serves multiple user types:

- **Insurance Carriers**: Multi-tenant oversight and management
- **Insurance Brokers**: Client management and policy administration
- **Insurance Agents**: Sales and customer service
- **Managing General Agents (MGAs)**: Delegated underwriting authority
- **Tenant Administrators**: Organization-level administration

### What makes Insurr Platform different from other insurance systems?

Key differentiators include:

- **Multi-tenant architecture** with complete data isolation
- **ACORD compliance** following industry standards
- **South African regulatory compliance** (FSCA, FICA, POPI)
- **Schema-based tenancy** for true data separation
- **Cross-tenant access** for carrier oversight
- **Built-in compliance monitoring** and reporting

## User Access and Accounts

### How do I get access to the platform?

Access is granted through your organization's administrator:

1. **For Intermediaries**: Contact your intermediary's principal or manager
2. **For Carriers**: Contact your carrier's IT administrator
3. **New Organizations**: Contact Insurr sales team for onboarding

### What are the different user roles available?

The platform has four main user roles:

=== "Super Admin"
    - System-wide access and management
    - Carrier and tenant creation
    - Global user administration
    - System monitoring and audit logs

=== "Carrier Users"
    - Cross-tenant access to all intermediaries
    - Premium setting and policy approval
    - Claims processing and management
    - Financial reporting and compliance monitoring

=== "Intermediary Users"
    - Tenant-specific access (own organization only)
    - Client management and policy creation
    - Claims submission and tracking
    - Commission monitoring

=== "Tenant Admins"
    - Administrative functions within tenant
    - User management for their organization
    - Basic reporting and configuration

### Can I access multiple tenants?

Access depends on your user type:

- **Carrier Users**: Yes, can access all intermediary tenants
- **Intermediary Users**: No, restricted to their own tenant only
- **Super Admins**: Yes, system-wide access
- **Tenant Admins**: No, restricted to their tenant

### How do I reset my password?

1. **Self-Service Reset**:
   - Click "Forgot Password" on login page
   - Enter your username or email
   - Follow instructions in reset email

2. **Administrator Reset**:
   - Contact your tenant administrator
   - Provide username and verification information
   - Administrator can reset password immediately

3. **Support Assistance**:
   - Contact platform support
   - Verify your identity
   - Support can initiate password reset

## Multi-Tenant System

### What is multi-tenancy?

Multi-tenancy means multiple organizations (tenants) can use the same platform while keeping their data completely separate. Each tenant operates in their own isolated environment with no access to other tenants' data.

### How is data separated between tenants?

The platform uses **schema-based isolation**:

- Each tenant has their own database schema
- Complete data separation at the database level
- No possibility of data mixing or cross-contamination
- Separate backups and recovery for each tenant

### Can tenants customize their environment?

Yes, tenants can customize:

- **Branding**: Logo, colors, company information
- **User Interface**: Dashboard layout and preferences
- **Workflows**: Custom approval processes
- **Reports**: Custom report templates
- **Settings**: Notification preferences and business rules

### How do carriers manage multiple intermediaries?

Carriers have special cross-tenant access:

- **Dashboard Overview**: See all intermediaries at once
- **Tenant Switching**: Quick switching between tenant environments
- **Aggregated Reporting**: Combined reports across all tenants
- **Centralized Management**: Set policies and procedures across tenants

## Products and Coverage

### What types of insurance products are supported?

Currently focused on **South African funeral insurance**:

- **Coverage Amounts**: R5,000 to R100,000
- **Age Range**: 18 to 75 years
- **Waiting Periods**: 6 months natural death, immediate accidental
- **Underwriting**: Simplified 10-question health assessment
- **Premium Payment**: Monthly, quarterly, or annual options

### Can the platform support other insurance products?

The platform is designed to be flexible and can be extended to support:

- **Life Insurance**: Term life, whole life, endowment policies
- **Disability Insurance**: Income protection and lump sum benefits
- **Health Insurance**: Medical schemes and gap cover
- **Investment Products**: Unit-linked and traditional savings

*Contact support for information about additional product implementation.*

### How are premiums calculated?

Premium calculation considers multiple factors:

- **Age**: Higher premiums for older applicants
- **Gender**: Actuarially based gender differences
- **Smoking Status**: Higher rates for smokers
- **Coverage Amount**: Proportional to benefit level
- **Health Assessment**: Based on health questionnaire responses
- **Geographic Location**: Provincial risk factors

## Compliance and Regulatory

### What regulatory requirements does the platform meet?

Full South African insurance compliance:

<div class="compliance-checklist">
  <ul>
    <li><strong>FSCA Licensed</strong>: Financial Sector Conduct Authority compliance</li>
    <li><strong>FICA Implementation</strong>: Know Your Customer procedures</li>
    <li><strong>POPI Act</strong>: Data protection and privacy compliance</li>
    <li><strong>TCF Framework</strong>: Treating Customers Fairly implementation</li>
    <li><strong>SARB Compliance</strong>: Exchange control and reporting</li>
  </ul>
</div>

### How does FICA compliance work in the platform?

FICA (Financial Intelligence Centre Act) compliance includes:

1. **Customer Identification**: RSA ID verification and validation
2. **Document Verification**: Automated document processing and verification
3. **Risk Assessment**: Ongoing customer risk monitoring
4. **Record Keeping**: 5-year retention of all FICA documentation
5. **Reporting**: Suspicious transaction monitoring and reporting

### What happens if there's a compliance issue?

The platform has built-in compliance monitoring:

- **Real-time Alerts**: Immediate notification of compliance issues
- **Automatic Remediation**: System prevents non-compliant actions
- **Audit Trail**: Complete record of all compliance-related activities
- **Reporting**: Regular compliance status reports
- **Support**: Dedicated compliance team for guidance

## Technical Questions

### What browsers are supported?

**Fully Supported**:
- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

**Mobile Support**:
- Safari on iOS 14+
- Chrome on Android 10+

**Not Supported**:
- Internet Explorer (any version)
- Opera Mini
- Browsers with JavaScript disabled

### Is the platform available on mobile devices?

Yes, the platform is responsive and works on mobile devices:

- **Mobile Web**: Full functionality through mobile browsers
- **Tablet Support**: Optimized for tablet use
- **Mobile App**: Native mobile app in development
- **Offline Capability**: Limited offline functionality for mobile

### How secure is the platform?

Security is a top priority:

- **Encryption**: Data encrypted at rest and in transit
- **Authentication**: Multi-factor authentication available
- **Access Control**: Role-based permissions and audit logging
- **Infrastructure**: Enterprise-grade hosting with 99.9% uptime
- **Compliance**: SOC 2 Type II and ISO 27001 certified

### Can the platform integrate with other systems?

Yes, comprehensive integration capabilities:

- **API Access**: RESTful API for system integration
- **Webhooks**: Real-time event notifications
- **File Import/Export**: Bulk data transfer capabilities
- **Single Sign-On**: SAML and OAuth 2.0 support
- **Third-party Tools**: Pre-built integrations with common business tools

## Billing and Pricing

### How is the platform priced?

Pricing is typically per-user, per-month with different tiers:

- **Basic Users**: Standard platform access
- **Advanced Users**: Additional features and permissions
- **Administrative Users**: Full tenant management capabilities
- **Enterprise**: Custom pricing for large implementations

*Contact sales for detailed pricing information.*

### Are there setup fees?

Setup fees depend on implementation complexity:

- **Standard Setup**: Basic tenant configuration
- **Custom Implementation**: Tailored workflows and integrations
- **Data Migration**: Importing existing policy and client data
- **Training**: User training and onboarding programs

### What payment methods are accepted?

- **Monthly Subscription**: Credit card or bank transfer
- **Annual Prepayment**: Bank transfer with discount
- **Enterprise Billing**: Custom billing arrangements
- **Multiple Currencies**: ZAR primary, USD/EUR available

## Support and Training

### What support is available?

Comprehensive support options:

- **24/7 Chat Support**: Real-time assistance
- **Email Support**: Detailed issue resolution
- **Phone Support**: Direct contact during business hours
- **Emergency Hotline**: 24/7 for critical issues
- **Knowledge Base**: Self-service documentation

### Is training provided?

Yes, multiple training options:

- **Self-paced Learning**: Online tutorials and documentation
- **Live Webinars**: Weekly training sessions
- **Custom Training**: On-site or virtual training programs
- **Certification Programs**: User competency certification
- **Train-the-Trainer**: Programs for internal training teams

### How often is the platform updated?

Regular update schedule:

- **Minor Updates**: Monthly feature improvements
- **Major Releases**: Quarterly significant enhancements
- **Security Updates**: As needed, typically within 24 hours
- **Compliance Updates**: Immediate updates for regulatory changes
- **User Notifications**: Advance notice of all updates

## Getting Started

### What do I need to get started?

**Technical Requirements**:
- Modern web browser
- Stable internet connection
- Valid email address
- Basic computer literacy

**Information Needed**:
- Organization details
- User roles and permissions
- Integration requirements
- Compliance obligations

### How long does implementation take?

Implementation timeline varies:

- **Basic Setup**: 1-2 weeks
- **Standard Implementation**: 4-6 weeks
- **Complex Integration**: 8-12 weeks
- **Enterprise Deployment**: 3-6 months

Timeline depends on customization requirements, data migration needs, and training scope.

### Where can I learn more?

**Resources**:
- **Product Demo**: Schedule a personalized demonstration
- **Documentation**: Comprehensive user guides and API documentation
- **Webinars**: Regular product overview sessions
- **Sales Team**: Contact for detailed discussions
- **Free Trial**: 30-day trial available for qualified organizations

---

**Still have questions?** Contact our support team at [support@insurr.com](mailto:support@insurr.com) or use the in-platform chat for immediate assistance.