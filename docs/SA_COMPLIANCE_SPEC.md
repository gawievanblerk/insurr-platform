# South African Funeral Insurance Compliance Specification

## Overview

This document outlines the South African regulatory compliance requirements for implementing funeral insurance in the Insurr platform. The specifications combine ACORD Life & Annuity standards with South African-specific regulatory requirements from FSCA, POPI Act, FICA, and other relevant legislation.

## 1. Regulatory Framework

### 1.1 Primary Regulators
- **FSCA (Financial Sector Conduct Authority)** - Market conduct regulation
- **PA (Prudential Authority)** - Prudential regulation  
- **FIC (Financial Intelligence Centre)** - Anti-money laundering compliance
- **POPIA (Protection of Personal Information Regulator)** - Data protection

### 1.2 Key Legislation
- **Insurance Act, 2017 (Act No. 18 of 2017)**
- **Financial Advisory and Intermediary Services Act (FAIS)**
- **Financial Intelligence Centre Act (FICA)**
- **Protection of Personal Information Act (POPIA)**
- **Consumer Protection Act (CPA)**
- **Treating Customers Fairly (TCF) framework**

## 2. Licensing Requirements

### 2.1 Financial Services Provider (FSP) License
- All funeral insurance providers must be registered as FSPs with FSCA
- FSP license required for underwriting and intermediary activities
- Key Individual (KI) must meet fit and proper requirements
- Annual compliance reports required

### 2.2 Funeral Parlour Restrictions
- Funeral parlours cannot self-underwrite insurance policies
- Must partner with licensed insurers for legitimate funeral insurance products
- FSCA Joint Communication 7 of 2024 addresses unauthorized activities

## 3. South African Personal Information Requirements

### 3.1 RSA ID Number Format and Validation
```
Format: YYMMDDSSSSCAZ (13 digits)
- YYMMDD: Date of birth (920220 = 20 Feb 1992)  
- SSSS: Gender identification (0000-4999 = Female, 5000-9999 = Male)
- C: Citizenship (0 = SA citizen, 1 = Permanent resident)
- A: Usually 8 for post-1980s IDs
- Z: Check digit
```

### 3.2 Address Requirements
- Physical address required (no PO Box numbers)
- Must include suburb and province
- Stand numbers acceptable in informal settlements
- Address verification documents must be <3 months old

### 3.3 South African Provinces (Required Field)
1. Eastern Cape (EC)
2. Free State (FS)
3. Gauteng (GP)
4. KwaZulu-Natal (KZN)
5. Limpopo (LP)
6. Mpumalanga (MP)
7. Northern Cape (NC)
8. North West (NW)
9. Western Cape (WC)

## 4. FICA Compliance (Know Your Customer)

### 4.1 Customer Due Diligence Requirements
All customers must provide:

#### 4.1.1 Identity Verification
- **SA Citizens**: Valid Smart ID Card (preferred) or Green ID Book
- **Foreign Nationals**: Valid passport + visa/permit
- **Juristic Persons**: Company registration documents

#### 4.1.2 Proof of Address (not older than 3 months)
- Municipal rates and taxes account
- Utility bill (electricity, water, gas)
- Bank statement
- Telephone account
- Lease agreement (with landlord's details)

#### 4.1.3 Proof of Income
- Salary certificate
- Bank statements (3 months)
- Payslips (3 months)
- For self-employed: Financial statements/tax returns

### 4.2 Enhanced Due Diligence
Required for:
- High-risk customers
- Politically Exposed Persons (PEPs)
- Non-resident customers
- Complex ownership structures

### 4.3 Ongoing Monitoring
- Transaction monitoring for suspicious activities
- Periodic KYC refresh (every 5 years minimum)
- Record retention for 5 years after relationship ends
- Suspicious transaction reporting to FIC

## 5. POPI Act Compliance (Data Protection)

### 5.1 Personal Information Processing
Must comply with 8 conditions:
1. **Accountability** - Responsible party compliance
2. **Processing Limitation** - Lawful processing only
3. **Purpose Specification** - Clear purpose statement
4. **Further Processing Limitation** - Compatible purposes only
5. **Information Quality** - Accurate and up-to-date
6. **Openness** - Transparent processing
7. **Security Safeguards** - Appropriate security measures
8. **Data Subject Participation** - Individual rights

### 5.2 Consent Requirements
- Explicit consent for processing personal information
- Separate consent for marketing communications
- Right to withdraw consent
- Clear privacy notice in preferred language

### 5.3 Data Subject Rights
- Access to personal information
- Correction of inaccurate information
- Deletion where legally permissible
- Objection to processing
- Portability of data

### 5.4 Technical and Organizational Measures
- Encryption of sensitive data
- Access controls and authentication
- Regular security assessments
- Data breach notification procedures
- Staff training and awareness

## 6. Funeral Insurance Specific Requirements

### 6.1 Product Design Standards
- **Minimum Cover**: R5,000 (aligned with average funeral costs)
- **Maximum Cover**: R100,000 (to prevent over-insurance)
- **Waiting Periods**: 6 months for natural death, immediate for accidents
- **Age Limits**: 0-75 years (varies by insurer)
- **Premium Payment**: Monthly, quarterly, or annual

### 6.2 Policy Documentation Requirements
- Policy schedule in customer's preferred language
- Benefit illustration showing premiums and payouts
- Policy conditions and exclusions
- Claims procedure and requirements
- Complaints procedure and contact details

### 6.3 Cooling-off Period
- 30-day cooling-off period from policy commencement
- Full premium refund if cancelled within cooling-off period
- Clear explanation of cooling-off rights

## 7. Payment Methods and Collections

### 7.1 Authorized Payment Methods

#### 7.1.1 Debit Orders (Preferred for Regular Premiums)
- **DebiCheck**: Electronic mandate with bank confirmation
- **Authenticated Collections**: Traditional debit orders
- **Early Debit Orders**: 1st-3rd of month collections
- Must comply with PASA (Payment Association SA) rules

#### 7.1.2 Stop Orders
- Customer-controlled bank instructions
- Less preferred due to customer control
- Higher lapse rates than debit orders

#### 7.1.3 Cash Payments
- Accept cash at approved collection points
- Must have proper receipting systems
- Money laundering controls for large cash amounts
- Popular in informal settlements and rural areas

#### 7.1.4 Electronic Payments
- Internet banking transfers
- Mobile banking apps
- ATM payments
- Card payments (in-branch/online)

### 7.2 Collection Practices
- Must comply with National Credit Act (NCA)
- Debt collection procedures must be fair
- Cannot use harassment or intimidation
- Must provide clear payment statements

## 8. Claims Management Requirements

### 8.1 Death Claims Process
- 48-hour claim notification requirement
- Required documents:
  - Death certificate (DHA-1663)
  - Police report (if unnatural death)
  - Identity document of deceased
  - Beneficiary identification and banking details
  - Medical practitioner's report (if required)

### 8.2 Claims Assessment
- Investigation for claims within waiting period
- Suicide exclusion (typically 2 years)
- Accidental death benefits (immediate)
- Natural death benefits (after waiting period)

### 8.3 Claims Payment
- Maximum 30 days for claim assessment
- Payment directly to nominated beneficiaries
- Proof of payment and claim settlement letter
- Unclaimed benefits handling procedures

## 9. Treating Customers Fairly (TCF)

### 9.1 Six TCF Outcomes
1. Customers confident they're dealing with firms where fair treatment is central
2. Products and services marketed and sold in ways that provide clear information
3. Customers receive clear information and kept appropriately informed
4. Product advice is suitable and considers customer circumstances
5. Products perform as firms have led customers to expect
6. Customers don't face unreasonable barriers to switching, claiming, or complaints

### 9.2 Implementation Requirements
- Regular TCF assessments and reporting
- Customer journey mapping
- Complaint handling procedures
- Fair pricing and product design
- Clear communication strategies

## 10. Technology and System Requirements

### 10.1 System Controls
- Audit trails for all transactions
- Automated regulatory reporting
- Customer communication preferences
- Multi-language support (11 official languages)
- Disaster recovery and business continuity

### 10.2 Data Storage and Security
- Local data storage requirements (where applicable)
- Cross-border data transfer limitations
- Cybersecurity framework compliance
- Regular penetration testing
- Incident response procedures

## 11. Reporting and Compliance

### 11.1 Regulatory Returns
- **FSCA Returns**: Quarterly conduct returns
- **PA Returns**: Prudential returns (if applicable)  
- **FIC Reports**: Suspicious transaction reports
- **SARB Reports**: Exchange control compliance

### 11.2 Management Information
- Policy persistency rates
- Claims ratios and payment times
- Complaint statistics and resolution times
- TCF metrics and customer outcomes
- Distribution channel performance

## 12. Consumer Protection

### 12.1 Fair Practices
- Plain language policy documentation
- No unfair contract terms
- Reasonable exclusions and waiting periods
- Fair claims assessment procedures
- Accessible complaints procedures

### 12.2 Financial Literacy
- Product education materials
- Understanding of insurance concepts
- Clear explanation of policy benefits
- Regular customer communication
- Support for vulnerable customers

## 13. Sanctions and Penalties

### 13.1 FSCA Enforcement
- Administrative penalties up to R50 million
- Debarment of key individuals
- License suspension or cancellation
- Public censure and naming

### 13.2 POPIA Penalties
- Administrative fines up to R10 million
- Criminal penalties for serious contraventions
- Civil claims from data subjects
- Reputational damage

## 14. Implementation Checklist

### 14.1 Pre-Launch Requirements
- [ ] FSP license obtained
- [ ] FICA compliance program implemented
- [ ] POPIA compliance framework in place
- [ ] Product design approved by compliance
- [ ] TCF assessment completed
- [ ] System controls tested
- [ ] Staff training completed

### 14.2 Operational Requirements
- [ ] Customer onboarding procedures
- [ ] Premium collection systems
- [ ] Claims management processes
- [ ] Complaint handling procedures
- [ ] Regulatory reporting systems
- [ ] Ongoing monitoring and review

## 15. Key Performance Indicators (KPIs)

### 15.1 Regulatory Compliance KPIs
- FICA compliance rate (target: 100%)
- Time to complete KYC (target: <48 hours)
- Claims payment time (target: <15 days average)
- Complaint resolution time (target: <20 days)
- Policy persistency rate (target: >85% at 12 months)

### 15.2 Customer Experience KPIs
- Customer satisfaction scores
- Policy lapse rates
- Claims approval rates
- Time to issue new policies
- Digital adoption rates

## Appendix A: South African Contact Details Format

### Phone Numbers
- Landline: +27 (area code) number (e.g., +27 11 123 4567)
- Mobile: +27 (mobile code) number (e.g., +27 82 123 4567)
- Area codes: 11 (Joburg), 21 (Cape Town), 31 (Durban), etc.
- Mobile codes: 60-69, 70-79, 81-84

### Postal Codes
- 4-digit postal codes for all areas
- Major cities: Cape Town (8001), Johannesburg (2001), Durban (4001)
- Rural areas have unique postal codes

## Appendix B: Language Requirements

### Official Languages (11 total)
1. Afrikaans
2. English  
3. isiNdebele
4. isiXhosa
5. isiZulu
6. Sepedi
7. Sesotho
8. Setswana
9. siSwati
10. Tshivenda
11. Xitsonga

Policy documents should be available in customer's preferred language, with English and Afrikaans as minimum requirements.

---

*This specification ensures full compliance with South African regulatory requirements while maintaining ACORD data standards for international compatibility.*