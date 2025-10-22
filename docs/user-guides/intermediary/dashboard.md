# Intermediary Dashboard

The Intermediary Dashboard is your central hub for managing clients, policies, claims, and commissions within your tenant. As an intermediary user <span class="user-role role-intermediary">INTERMEDIARY</span>, you have full access to your organization's data while maintaining complete isolation from other tenants.

## Dashboard Overview

Your dashboard provides a comprehensive view of your intermediary operations with real-time metrics and quick access to key functions.

### Key Performance Indicators

=== "Sales Metrics"
    - **Active Policies**: Total policies currently in force
    - **Monthly Sales**: New policies sold this month
    - **Premium Volume**: Total monthly premium collections
    - **Sales Target**: Progress toward monthly/annual targets
    - **Conversion Rate**: Quote-to-policy conversion percentage

=== "Client Management"
    - **Active Clients**: Total active client base
    - **New Clients**: Clients added this month
    - **Client Retention**: Percentage of retained clients
    - **FICA Compliance**: Percentage of FICA-compliant clients
    - **Outstanding Requirements**: Clients with pending documentation

=== "Commission Tracking"
    - **Monthly Commission**: Earned commission for current month
    - **Outstanding Commission**: Commission pending payment
    - **YTD Commission**: Year-to-date commission earnings
    - **Commission Rate**: Current effective commission rate
    - **Next Payment Date**: When next commission payment is due

=== "Claims Activity"
    - **Open Claims**: Claims currently being processed
    - **Claims This Month**: New claims submitted this month
    - **Settlement Ratio**: Percentage of claims settled
    - **Average Settlement Time**: Time from submission to settlement
    - **Outstanding Documentation**: Claims awaiting documents

## Navigation Menu

### Client Management Hub
Comprehensive client relationship management tools:

<div class="process-step">
  <div class="process-step-number">1</div>
  <div class="process-step-content">
    <strong>Client Database</strong><br>
    Search, view, and manage all client information with advanced filtering and sorting capabilities.
  </div>
</div>

<div class="process-step">
  <div class="process-step-number">2</div>
  <div class="process-step-content">
    <strong>FICA Compliance</strong><br>
    Monitor and manage FICA compliance status for all clients with automated alerts and workflows.
  </div>
</div>

<div class="process-step">
  <div class="process-step-number">3</div>
  <div class="process-step-content">
    <strong>Document Management</strong><br>
    Upload, view, and manage client documents with OCR processing and automatic classification.
  </div>
</div>

### Policy Administration
Complete policy lifecycle management:

#### New Business
- **Quote Generation**: Create instant quotes with multiple coverage options
- **Application Processing**: Digital application capture with e-signatures
- **Underwriting Support**: Health questionnaire and risk assessment tools
- **Policy Issuance**: Automated policy document generation and delivery

#### Policy Servicing
- **Policy Amendments**: Coverage changes, beneficiary updates, premium adjustments
- **Payment Management**: Premium collection, payment method changes, arrears management
- **Reinstatement**: Lapsed policy reinstatement procedures
- **Cancellation**: Policy cancellation processing and refund calculations

### Claims Management
Streamlined claims processing workflow:

=== "Claims Submission"
    **Step 1: Initial Submission**
    - Digital claim form completion
    - Required document upload (death certificate, ID copies, etc.)
    - Automatic eligibility checking
    - Claim number generation and tracking
    
    **Step 2: Documentation**
    - Outstanding document tracking
    - Document verification status
    - Additional information requests
    - Client communication management

=== "Claims Tracking"
    **Progress Monitoring**
    - Real-time claim status updates
    - Estimated settlement timeframes
    - Required actions and next steps
    - Communication history log
    
    **Settlement Processing**
    - Settlement amount calculations
    - Payment method verification
    - Final settlement authorization
    - Settlement confirmation and documentation

### Commission Center
Track and manage your commission earnings:

#### Commission Dashboard
- **Current Month Performance**: Sales and commission breakdown
- **Payment History**: Detailed commission payment records
- **Rate Information**: Current commission rates and structures
- **Performance Bonuses**: Eligibility and calculation for performance bonuses

#### Commission Reports
- **Monthly Statements**: Detailed commission statements
- **YTD Summary**: Year-to-date commission summary
- **Product Analysis**: Commission by product type
- **Client Analysis**: Commission by client relationship

## Quick Actions Panel

### Daily Tasks
<div class="api-endpoint">
  <span class="api-method post">CREATE</span> New Client Record
</div>
<div class="api-endpoint">
  <span class="api-method post">GENERATE</span> Policy Quote
</div>
<div class="api-endpoint">
  <span class="api-method get">REVIEW</span> Pending Applications
</div>
<div class="api-endpoint">
  <span class="api-method post">SUBMIT</span> Claim Documentation
</div>
<div class="api-endpoint">
  <span class="api-method get">CHECK</span> FICA Compliance Status
</div>

### Weekly Tasks
<div class="api-endpoint">
  <span class="api-method get">REVIEW</span> Commission Performance
</div>
<div class="api-endpoint">
  <span class="api-method put">UPDATE</span> Client Information
</div>
<div class="api-endpoint">
  <span class="api-method get">FOLLOW UP</span> Outstanding Requirements
</div>
<div class="api-endpoint">
  <span class="api-method get">ANALYZE</span> Sales Pipeline
</div>

### Monthly Tasks
<div class="api-endpoint">
  <span class="api-method post">GENERATE</span> Monthly Reports
</div>
<div class="api-endpoint">
  <span class="api-method get">REVIEW</span> Client Portfolio Health
</div>
<div class="api-endpoint">
  <span class="api-method put">UPDATE</span> Marketing Campaigns
</div>
<div class="api-endpoint">
  <span class="api-method get">PLAN</span> Next Month Targets
</div>

## Role-Based Permissions

| Function | Representative | Supervisor | Manager | Principal |
|----------|:--------------:|:----------:|:-------:|:---------:|
| Create Policies | <span class="permission-yes">✓</span> | <span class="permission-yes">✓</span> | <span class="permission-yes">✓</span> | <span class="permission-yes">✓</span> |
| Modify Policies | <span class="permission-conditional">⚠</span> | <span class="permission-yes">✓</span> | <span class="permission-yes">✓</span> | <span class="permission-yes">✓</span> |
| View Commissions | <span class="permission-yes">✓</span> | <span class="permission-yes">✓</span> | <span class="permission-yes">✓</span> | <span class="permission-yes">✓</span> |
| Manage Clients | <span class="permission-yes">✓</span> | <span class="permission-yes">✓</span> | <span class="permission-yes">✓</span> | <span class="permission-yes">✓</span> |
| Submit Claims | <span class="permission-yes">✓</span> | <span class="permission-yes">✓</span> | <span class="permission-yes">✓</span> | <span class="permission-yes">✓</span> |
| View All Clients | <span class="permission-no">✗</span> | <span class="permission-conditional">⚠</span> | <span class="permission-yes">✓</span> | <span class="permission-yes">✓</span> |
| Manage Users | <span class="permission-no">✗</span> | <span class="permission-no">✗</span> | <span class="permission-conditional">⚠</span> | <span class="permission-yes">✓</span> |
| System Settings | <span class="permission-no">✗</span> | <span class="permission-no">✗</span> | <span class="permission-no">✗</span> | <span class="permission-yes">✓</span> |

**Legend:**
- <span class="permission-yes">✓</span> Full Access
- <span class="permission-conditional">⚠</span> Limited Access (own clients/territory only)
- <span class="permission-no">✗</span> No Access

## Compliance Monitoring

### FICA Compliance Dashboard
Monitor your organization's FICA compliance status:

<div class="compliance-checklist">
  <ul>
    <li>Client identification and verification completed</li>
    <li>Proof of address documentation current</li>
    <li>Income verification where required</li>
    <li>Enhanced due diligence for high-risk clients</li>
    <li>Ongoing monitoring procedures active</li>
    <li>5-year review schedule maintained</li>
    <li>Suspicious transaction monitoring operational</li>
  </ul>
</div>

### POPI Act Compliance
Ensure data protection compliance:

!!! popi "Data Protection Requirements"
    - **Consent Management**: Active consent records for all data processing
    - **Purpose Limitation**: Data used only for stated insurance purposes
    - **Data Minimization**: Only collect necessary client information
    - **Storage Limitation**: Automatic data retention policy enforcement
    - **Security Measures**: Encrypted storage and secure transmission
    - **Access Controls**: Role-based access to client information

## Performance Tracking

### Sales Performance Metrics
Track your performance against targets and industry benchmarks:

=== "Individual Performance"
    - **Policies Sold**: Monthly and YTD policy counts
    - **Premium Volume**: Total premium value generated
    - **Client Acquisition**: New clients acquired this period
    - **Product Mix**: Distribution across product types
    - **Territory Coverage**: Geographic sales distribution

=== "Team Performance"
    - **Team Rankings**: Performance relative to other representatives
    - **Team Targets**: Progress toward team sales objectives
    - **Collaboration Metrics**: Joint sales and referral activity
    - **Training Completion**: Compliance and skills training status

### Quality Metrics
Monitor the quality of your business:

- **Lapse Rates**: Percentage of policies that lapse within first year
- **Claim Ratios**: Claims as percentage of premiums for your book
- **Customer Satisfaction**: Client feedback and satisfaction scores
- **Documentation Quality**: Percentage of complete applications submitted
- **Compliance Scores**: FICA and regulatory compliance ratings

## Alerts and Notifications

### Real-Time Alerts
- **Policy Approvals**: Notifications when policies are approved or declined
- **Claim Updates**: Status changes on submitted claims
- **Payment Issues**: Failed premium collections or payment problems
- **Compliance Alerts**: FICA compliance issues or documentation requirements
- **Commission Payments**: Commission payment confirmations

### Scheduled Notifications
- **Daily Summary**: Summary of new leads, applications, and claims
- **Weekly Performance**: Performance metrics and target progress
- **Monthly Commission**: Commission statements and payment notifications
- **Quarterly Reviews**: Performance reviews and goal setting reminders

## Getting Started Guide

### New Intermediary Setup
1. **Profile Completion**: Complete your intermediary profile and FSP information
2. **User Setup**: Add team members and assign appropriate roles
3. **Territory Configuration**: Set up your authorized territories and products
4. **Commission Rates**: Verify your commission rates and payment preferences
5. **Training Completion**: Complete required platform and compliance training

### Daily Workflow
1. **Dashboard Review**: Check KPIs and overnight activity
2. **Client Follow-up**: Contact clients with outstanding requirements
3. **Quote Generation**: Respond to new quote requests
4. **Application Processing**: Submit completed applications for underwriting
5. **Claims Follow-up**: Check status of pending claims and provide updates

### Best Practices
- **Document Management**: Upload all required documents promptly
- **FICA Compliance**: Complete FICA verification before policy issuance
- **Client Communication**: Maintain regular contact with all clients
- **Data Quality**: Ensure all client information is accurate and current
- **Compliance Training**: Stay current with regulatory requirements

## Support Resources

!!! tip "Intermediary Support"
    - **Platform Training**: [Comprehensive training modules](../../business-processes/policy-lifecycle.md)
    - **FICA Guidance**: [FICA compliance procedures](../intermediary/fica-compliance.md)
    - **Commission Support**: [Commission calculation explanations](../intermediary/commission-tracking.md)
    - **Technical Help**: [Troubleshooting guide](../../troubleshooting/common-issues.md)
    - **Regulatory Updates**: [SA compliance requirements](../../compliance/fsca-requirements.md)

---

**Next**: [Client Management →](client-management.md)