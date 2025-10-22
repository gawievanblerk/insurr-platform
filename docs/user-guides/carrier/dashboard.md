# Carrier Dashboard

The Carrier Dashboard provides a comprehensive overview of all intermediary tenants, key performance indicators, and administrative functions available to carrier users.

## Dashboard Overview

As a carrier user <span class="user-role role-carrier">CARRIER</span>, you have cross-tenant access to manage all intermediary partners and oversee the entire insurance operation.

### Key Performance Indicators

The dashboard displays real-time metrics across all tenants:

=== "Business Metrics"
    - **Total Active Policies**: Across all intermediary tenants
    - **Monthly Premium Volume**: ZAR value of premiums collected
    - **Claims Ratio**: Claims paid vs premiums received
    - **New Business Growth**: Month-over-month policy growth
    - **Commission Payable**: Outstanding commission owed to intermediaries

=== "Tenant Management"
    - **Active Tenants**: Number of operational intermediary tenants
    - **Pending Approvals**: Policies requiring carrier approval
    - **Compliance Status**: Regulatory compliance across all tenants
    - **Outstanding Issues**: Items requiring carrier attention

=== "Financial Overview"
    - **Premium Collections**: Real-time premium collection status
    - **Outstanding Premiums**: Overdue premium amounts
    - **Claims Reserves**: Total claims reserves held
    - **Solvency Position**: Current solvency ratio and capital adequacy

## Navigation Menu

### Multi-Tenant Overview
Quick access to all intermediary tenants with key metrics for each:

<div class="process-step">
  <div class="process-step-number">1</div>
  <div class="process-step-content">
    <strong>Tenant List View</strong><br>
    View all intermediary tenants with status indicators, policy counts, and premium volumes.
  </div>
</div>

<div class="process-step">
  <div class="process-step-number">2</div>
  <div class="process-step-content">
    <strong>Tenant Deep Dive</strong><br>
    Click any tenant to access their detailed dashboard and manage their specific operations.
  </div>
</div>

### Premium Management
Set and adjust premium rates across products and territories:

- **Product Configuration**: Manage funeral insurance products and coverage limits
- **Premium Rating**: Set age, gender, and risk-based premium factors
- **Territory Pricing**: Geographic premium adjustments
- **Rate Changes**: Implement and track premium rate modifications

### Policy Approval Workflow
Review and approve policies requiring carrier oversight:

!!! info "Approval Requirements"
    Policies requiring carrier approval based on:
    
    - **Coverage Amount**: Above intermediary binding authority
    - **Risk Factors**: High-risk applicants or unusual circumstances
    - **Compliance Issues**: FICA or underwriting concerns
    - **System Flags**: Automated underwriting system alerts

### Claims Processing
Comprehensive claims management across all tenants:

=== "Claims Dashboard"
    - **Pending Claims**: All claims awaiting carrier decision
    - **Claim Reserves**: Current reserve amounts by claim
    - **Settlement History**: Detailed claim payment records
    - **Fraud Indicators**: Claims flagged for investigation

=== "Claims Workflow"
    1. **Initial Review**: Validate claim documentation and eligibility
    2. **Investigation**: Conduct necessary investigations for complex claims
    3. **Settlement Decision**: Approve, deny, or request additional information
    4. **Payment Processing**: Authorize claim payments and reserve releases

### Intermediary Management
Manage relationships with all intermediary partners:

#### Intermediary Performance Monitoring
- **Sales Performance**: Policy sales and premium volume by intermediary
- **Quality Metrics**: Lapse rates, claim ratios, and customer satisfaction
- **Compliance Scores**: FICA compliance and regulatory adherence
- **Commission Analysis**: Commission rates and payment history

#### Intermediary Support
- **Training Programs**: Access to carrier-provided training materials
- **Marketing Support**: Co-branded marketing materials and campaigns
- **Technical Support**: Platform usage and troubleshooting assistance
- **Compliance Guidance**: Regulatory requirement interpretation and guidance

## Quick Actions

### Daily Tasks
<div class="api-endpoint">
  <span class="api-method get">VIEW</span> Pending Policy Approvals
</div>
<div class="api-endpoint">
  <span class="api-method get">REVIEW</span> New Claims Submissions
</div>
<div class="api-endpoint">
  <span class="api-method get">MONITOR</span> Premium Collection Status
</div>
<div class="api-endpoint">
  <span class="api-method get">CHECK</span> Compliance Alerts
</div>

### Weekly Tasks
<div class="api-endpoint">
  <span class="api-method post">GENERATE</span> Intermediary Performance Reports
</div>
<div class="api-endpoint">
  <span class="api-method put">UPDATE</span> Premium Rates and Product Terms
</div>
<div class="api-endpoint">
  <span class="api-method get">REVIEW</span> Commission Calculations and Payments
</div>
<div class="api-endpoint">
  <span class="api-method get">ANALYZE</span> Claims Experience and Trends
</div>

### Monthly Tasks
<div class="api-endpoint">
  <span class="api-method post">SUBMIT</span> FSCA Regulatory Returns
</div>
<div class="api-endpoint">
  <span class="api-method get">CONDUCT</span> Intermediary Business Reviews
</div>
<div class="api-endpoint">
  <span class="api-method put">ADJUST</span> Product Strategy and Pricing
</div>
<div class="api-endpoint">
  <span class="api-method get">ASSESS</span> Capital Adequacy and Solvency

## Permission Matrix

| Function | Underwriter | Claims Adjuster | Manager | Executive |
|----------|:-----------:|:---------------:|:-------:|:---------:|
| View All Tenants | <span class="permission-yes">✓</span> | <span class="permission-yes">✓</span> | <span class="permission-yes">✓</span> | <span class="permission-yes">✓</span> |
| Set Premium Rates | <span class="permission-conditional">⚠</span> | <span class="permission-no">✗</span> | <span class="permission-yes">✓</span> | <span class="permission-yes">✓</span> |
| Approve Policies | <span class="permission-yes">✓</span> | <span class="permission-no">✗</span> | <span class="permission-yes">✓</span> | <span class="permission-yes">✓</span> |
| Process Claims | <span class="permission-conditional">⚠</span> | <span class="permission-yes">✓</span> | <span class="permission-yes">✓</span> | <span class="permission-yes">✓</span> |
| Manage Intermediaries | <span class="permission-no">✗</span> | <span class="permission-no">✗</span> | <span class="permission-yes">✓</span> | <span class="permission-yes">✓</span> |
| Financial Reports | <span class="permission-conditional">⚠</span> | <span class="permission-conditional">⚠</span> | <span class="permission-yes">✓</span> | <span class="permission-yes">✓</span> |

**Legend:**
- <span class="permission-yes">✓</span> Full Access
- <span class="permission-conditional">⚠</span> Limited Access (based on additional permissions)
- <span class="permission-no">✗</span> No Access

## Alerts and Notifications

### Real-time Alerts
- **Policy Approvals**: New policies requiring carrier approval
- **Large Claims**: Claims above automatic settlement limits
- **Compliance Issues**: FICA or regulatory compliance concerns
- **System Issues**: Technical problems affecting operations

### Daily Notifications
- **Performance Summary**: Key metrics and trends
- **Exception Reports**: Unusual activity or variance alerts
- **Regulatory Updates**: New requirements or compliance changes
- **Market Intelligence**: Industry news and competitive updates

## Quick Start Guide

### First-Time Login
1. **Review Dashboard**: Familiarize yourself with the KPI overview
2. **Check Pending Items**: Address any immediate approval requirements
3. **Verify Permissions**: Ensure your role permissions are correctly configured
4. **Set Preferences**: Configure notification preferences and dashboard layout

### Daily Workflow
1. **Morning Review**: Check overnight policy applications and claims
2. **Approval Queue**: Process pending policy approvals
3. **Claims Review**: Handle new claims submissions
4. **Performance Monitoring**: Review intermediary performance metrics
5. **Exception Handling**: Address any alerts or system notifications

## Getting Help

!!! tip "Carrier Support Resources"
    - **User Guide**: [Complete Carrier User Guide](../carrier/multi-tenant-overview.md)
    - **Training Materials**: Access carrier-specific training modules
    - **Technical Support**: [Contact carrier support team](../../troubleshooting/contact-support.md)
    - **Regulatory Guidance**: [SA Compliance Documentation](../../compliance/fsca-requirements.md)

---

**Next**: [Multi-Tenant Overview →](multi-tenant-overview.md)