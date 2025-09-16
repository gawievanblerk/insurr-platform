# ACORD-Compliant Funeral Insurance Specification

## Overview

This document outlines the ACORD-compliant specifications for implementing funeral insurance (also known as final expense or burial insurance) in the Insurr platform. The specifications are based on ACORD Life & Annuity data standards, adapted for the specific requirements of funeral insurance products.

## 1. Product Classification

### Insurance Type
- **Primary Category**: Life Insurance
- **Sub-category**: Final Expense/Burial Insurance
- **ACORD Product Code**: LIFE-FE (Final Expense)
- **Coverage Type**: Whole Life (Permanent)

### Key Characteristics
- Simplified underwriting process
- No medical exam required (in most cases)
- Fixed premiums that never increase
- Guaranteed acceptance options available
- Coverage amounts typically $5,000 - $50,000
- Immediate or graded death benefits

## 2. ACORD Data Elements - Core Fields

### 2.1 Applicant Information (ACORD Standard)

#### Personal Identification
- **FirstName** (Required): String, max 50 chars
- **MiddleName** (Optional): String, max 50 chars
- **LastName** (Required): String, max 50 chars
- **Suffix** (Optional): String, max 10 chars
- **DateOfBirth** (Required): Date (YYYY-MM-DD)
- **Gender** (Required): M/F/U (Male/Female/Unknown)
- **MaritalStatus** (Required): S/M/D/W/P (Single/Married/Divorced/Widowed/Partner)

#### Identification Numbers
- **SSN/TaxID** (Required): String, encrypted
- **DriversLicenseNumber** (Optional): String
- **DriversLicenseState** (Optional): String, 2 chars

#### Contact Information
- **PrimaryPhone** (Required): String, E.164 format
- **SecondaryPhone** (Optional): String, E.164 format
- **Email** (Required): String, valid email format
- **PreferredContactMethod** (Required): Phone/Email/Mail/SMS

#### Address Information (ACORD Address Format)
- **AddressLine1** (Required): String, max 100 chars
- **AddressLine2** (Optional): String, max 100 chars
- **City** (Required): String, max 50 chars
- **StateProvince** (Required): String, max 50 chars
- **PostalCode** (Required): String, max 15 chars
- **Country** (Required): String, ISO 3166-1 alpha-2

#### Mailing Address (if different)
- Same structure as above with "Mail" prefix

### 2.2 Coverage Information

#### Policy Details
- **CoverageAmount** (Required): Decimal, min $5,000, max $50,000
- **PolicyType** (Required): "WholeLife"
- **PremiumPaymentFrequency** (Required): Monthly/Quarterly/Semi-Annual/Annual
- **PremiumAmount** (Calculated): Decimal
- **EffectiveDate** (Required): Date
- **ApplicationDate** (Required): Date
- **UnderwritingType** (Required): Simplified/Guaranteed

#### Rider Options
- **AccidentalDeathBenefit** (Optional): Boolean
- **AccidentalDeathAmount** (Optional): Decimal
- **ChildRider** (Optional): Boolean
- **ChildRiderAmount** (Optional): Decimal

### 2.3 Beneficiary Information (ACORD Beneficiary Structure)

For each beneficiary (minimum 1 required):

#### Primary Beneficiaries
- **BeneficiaryType** (Required): Person/Trust/Estate/Charity
- **FirstName** (Required if Person): String
- **LastName** (Required if Person): String
- **DateOfBirth** (Required if Person): Date
- **SSN** (Optional): String, encrypted
- **Relationship** (Required): Spouse/Child/Parent/Sibling/Other
- **SharePercentage** (Required): Decimal, 0-100
- **Address** (Required): ACORD Address structure

#### Contingent Beneficiaries (Optional)
- Same structure as Primary with "Contingent" prefix

### 2.4 Health Questions (Simplified Underwriting)

#### Basic Health Declaration
- **Height** (Required): Integer (inches or cm)
- **Weight** (Required): Integer (lbs or kg)
- **TobaccoUse** (Required): Boolean
- **TobaccoType** (If Yes): Cigarettes/Cigars/Pipe/Chewing/Vaping
- **TobaccoLastUse** (If Yes): Date

#### Simplified Health Questions (Yes/No)
1. **Hospitalized2Years**: Hospitalized in past 2 years?
2. **Terminal Illness**: Currently have terminal illness?
3. **AIDS_HIV**: Diagnosed with AIDS or HIV?
4. **OrganTransplant**: Awaiting organ transplant?
5. **Dialysis**: Currently on dialysis?
6. **Cancer5Years**: Cancer treatment in past 5 years?
7. **HeartCondition**: Heart disease or stroke?
8. **Diabetes**: Diabetes requiring insulin?
9. **COPD**: Chronic lung disease?
10. **LiverDisease**: Cirrhosis or chronic liver disease?

### 2.5 Payment Information

#### Payment Method
- **PaymentMethod** (Required): ACH/Credit/Debit/Check
- **AccountType** (If ACH): Checking/Savings
- **RoutingNumber** (If ACH): String, 9 digits
- **AccountNumber** (If ACH): String, encrypted
- **CardNumber** (If Card): String, encrypted
- **CardExpiration** (If Card): MM/YY
- **CardCVV** (If Card): String, encrypted

#### Billing Information
- **BillingDay** (Required): Integer, 1-28
- **InitialPaymentAmount** (Required): Decimal
- **RecurringPaymentAmount** (Required): Decimal

### 2.6 Authorization and Signatures

#### Electronic Signature Requirements
- **ApplicantSignature** (Required): Electronic signature capture
- **ApplicantSignatureDate** (Required): DateTime
- **ApplicantIPAddress** (Required): String
- **ApplicantConsent** (Required): Boolean
- **ConsentTimestamp** (Required): DateTime

#### Owner Signature (if different from insured)
- Same structure with "Owner" prefix

### 2.7 Agent/Producer Information

- **ProducerCode** (Required): String
- **ProducerName** (Required): String
- **ProducerNPN** (Required): String (National Producer Number)
- **ProducerPhone** (Required): String
- **ProducerEmail** (Required): String
- **WritingAgentCode** (Optional): String
- **ServicingAgentCode** (Optional): String

## 3. Business Rules and Validations

### 3.1 Age Requirements
- **Minimum Age**: 0 years (with parent/guardian as owner)
- **Maximum Age**: 85 years (varies by state)
- **Senior Products**: Special rates for 50-85 age group

### 3.2 Coverage Limits
- **Minimum Coverage**: $5,000
- **Maximum Coverage**: $50,000
- **Coverage Increments**: $1,000

### 3.3 Premium Calculations
Base premium factors:
- Age at application
- Gender
- Tobacco use status
- Coverage amount
- Payment frequency
- State of residence

### 3.4 Underwriting Rules

#### Simplified Underwriting
- No medical exam required
- Health questionnaire only
- Instant decision in most cases
- Full death benefit from day one

#### Guaranteed Acceptance
- No health questions
- Ages 50-85 (varies by state)
- Graded death benefit period:
  - Year 1: Return of premiums paid
  - Year 2: 50% of death benefit
  - Year 3+: Full death benefit
  - Exception: Accidental death pays full benefit immediately

### 3.5 State-Specific Requirements
- Compliance with state insurance regulations
- State-specific forms and disclosures
- Replacement form requirements
- Free-look period (typically 30 days)

## 4. Document Requirements

### 4.1 Required Forms
- **Application Form**: ACORD L101 equivalent for Final Expense
- **Authorization Forms**: HIPAA, MIB, Prescription Database
- **Beneficiary Designation**: ACORD standard format
- **Payment Authorization**: ACH/Card authorization
- **State-Specific Forms**: As required by jurisdiction

### 4.2 Disclosures
- **Product Illustration**: Showing premiums and benefits
- **Policy Summary**: Key features and limitations
- **Privacy Notice**: HIPAA and data usage
- **Replacement Notice**: If replacing existing coverage

## 5. Workflow States

### 5.1 Application Status
1. **Draft**: Application started but not submitted
2. **Submitted**: Application submitted for review
3. **UnderwritingReview**: In underwriting process
4. **PendingRequirements**: Additional information needed
5. **Approved**: Application approved
6. **Issued**: Policy issued
7. **Delivered**: Policy delivered to customer
8. **InForce**: Policy active and premium paid
9. **Declined**: Application declined
10. **Withdrawn**: Application withdrawn by applicant
11. **NotTaken**: Approved but not accepted

### 5.2 Policy Status
1. **Active**: Policy in force with current premiums
2. **Grace**: In grace period for payment
3. **Lapsed**: Policy lapsed due to non-payment
4. **Reinstated**: Previously lapsed, now active
5. **Reduced**: Reduced paid-up status
6. **Matured**: Policy matured
7. **Surrendered**: Policy surrendered for cash value
8. **Death Claim**: Death claim in process
9. **Terminated**: Policy terminated

## 6. Integration Requirements

### 6.1 External Systems
- **MIB (Medical Information Bureau)**: Check for previous applications
- **Prescription Database**: Verify medication history
- **DMV Database**: Verify identity
- **OFAC Check**: Compliance screening
- **State Insurance Department**: Licensing and compliance

### 6.2 Payment Gateways
- ACH processing for bank drafts
- Credit/Debit card processing
- Premium payment scheduling
- NSF handling and retry logic

### 6.3 Document Management
- Electronic application storage
- Policy document generation
- Delivery confirmation tracking
- Document retention per regulations

## 7. Reporting Requirements

### 7.1 Regulatory Reports
- State insurance department filings
- Premium tax reporting
- Market conduct reporting
- Claims reporting

### 7.2 Business Reports
- Application metrics
- Underwriting decisions
- Policy persistency
- Claims ratios
- Agent production

## 8. Security and Compliance

### 8.1 Data Security
- PCI DSS compliance for payment data
- HIPAA compliance for health information
- Encryption at rest and in transit
- Access controls and audit logging

### 8.2 Regulatory Compliance
- State insurance regulations
- Federal regulations (OFAC, AML)
- TCPA compliance for communications
- CAN-SPAM compliance for emails

## 9. Implementation Notes

### 9.1 Database Schema Updates
The following Django models need to be created or updated:
- `FuneralPolicy` (extends base Policy)
- `SimplifiedHealthQuestionnaire`
- `BeneficiaryDesignation`
- `PaymentAuthorization`
- `UnderwritingDecision`

### 9.2 API Endpoints
Required REST API endpoints following ACORD standards:
- `POST /api/v1/funeral/quote` - Get premium quote
- `POST /api/v1/funeral/application` - Submit application
- `GET /api/v1/funeral/application/{id}` - Get application status
- `PUT /api/v1/funeral/application/{id}` - Update application
- `POST /api/v1/funeral/underwriting/decision` - Record decision
- `POST /api/v1/funeral/policy/issue` - Issue policy

### 9.3 Validation Rules
All fields must be validated according to ACORD standards:
- Format validation (dates, numbers, etc.)
- Business rule validation
- Cross-field validation
- State-specific validation

## 10. Testing Requirements

### 10.1 Test Scenarios
- Various age groups (child, adult, senior)
- Different health profiles
- All payment methods
- State-specific scenarios
- Declined application handling
- Policy lapse and reinstatement

### 10.2 Compliance Testing
- Regulatory compliance verification
- Security testing
- Performance testing
- Integration testing with external systems

---

## Appendix A: State Variations

Different states may have variations in:
- Age limits
- Coverage amounts
- Graded benefit periods
- Required forms and disclosures
- Free-look periods
- Premium tax rates

## Appendix B: Glossary

- **Final Expense Insurance**: Life insurance designed to cover funeral and burial costs
- **Graded Death Benefit**: Reduced benefit in early policy years
- **Guaranteed Acceptance**: No health questions required
- **Simplified Underwriting**: Limited health questions, no medical exam
- **Free-Look Period**: Time to review and cancel policy for full refund

---

*This specification is based on ACORD Life & Annuity standards adapted for funeral insurance products. Implementation should follow ACORD data standards and formats where applicable.*