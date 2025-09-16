# Insurr Simple Workflows Specification

## Overview

This document outlines the extremely simple, intuitive user interface design for the Insurr platform. The interface follows a "what do you want to do today?" approach with clear action cards, guided workflows, and bulk operations support.

## Design Philosophy

### Core Principles
1. **Task-Oriented Interface** - Users think in terms of tasks, not system features
2. **Progressive Disclosure** - Show only what's needed at each step
3. **Clear Visual Hierarchy** - Use cards, icons, and colors to guide users
4. **Contextual Help** - Inline assistance without overwhelming
5. **Bulk Operations** - Support for processing multiple items efficiently
6. **Mobile-First** - Optimized for smartphones and tablets

### User Types
1. **Agents/Brokers** - Sell policies, manage clients, process applications
2. **Underwriters** - Review applications, make decisions
3. **Customer Service** - Handle inquiries, policy changes, claims
4. **Claims Assessors** - Process death claims
5. **Administrators** - Bulk operations, reporting, system management

## Main Dashboard - "What do you want to do today?"

### Primary Action Cards (Large, Prominent)

#### 🏠 **New Customer**
- **Icon**: Person with plus sign
- **Description**: "Add a new customer and create their first policy"
- **Quick Actions**:
  - Start New Application
  - Import Customer Data
  - Quick Quote

#### 📋 **Existing Customer**
- **Icon**: Person with document
- **Description**: "Find and work with existing customers"
- **Quick Actions**:
  - Search Customer
  - Recent Customers (last 10)
  - Customer Due for Review

#### 💰 **Claims**
- **Icon**: Money with shield
- **Description**: "Process death benefit claims"
- **Quick Actions**:
  - New Claim
  - Pending Claims (count badge)
  - Claims Due for Review

#### 📊 **Reports & Admin**
- **Icon**: Chart/graph
- **Description**: "View reports and administrative tasks"
- **Quick Actions**:
  - Today's Summary
  - Bulk Operations
  - Regulatory Reports

### Secondary Action Cards (Smaller)

#### ⚡ **Quick Tasks**
- Search by ID Number
- Search by Policy Number
- Outstanding Premium Payments
- Policies Due for Renewal

#### 📈 **My Performance**
- Policies Sold This Month
- Commission Earned
- Customer Satisfaction Score
- Tasks Due Today

## Detailed Workflow Specifications

### 1. New Customer Workflow

#### Step 1: Choose Your Path
```
┌─────────────────────┐    ┌─────────────────────┐    ┌─────────────────────┐
│   🏃‍♂️ Quick Start      │    │   📝 Full Application   │    │   📤 Bulk Import       │
│                     │    │                     │    │                     │
│ Basic info + policy │    │ Complete FICA docs  │    │ Upload spreadsheet  │
│ (5 minutes)         │    │ (15 minutes)        │    │ (Multiple customers) │
└─────────────────────┘    └─────────────────────┘    └─────────────────────┘
```

#### Quick Start Path
**Screen 1: Customer Basics**
```
Personal Information (Required)
┌─────────────────────────────────────────────┐
│ First Name: [________________]              │
│ Last Name:  [________________]              │
│ ID Number:  [_____________] (Auto-validates)│
│ Mobile:     [+27 ___________]               │
│ Email:      [________________@_____]        │
│                                             │
│ Address (Physical)                          │
│ Street:     [________________]              │
│ Suburb:     [________________]              │
│ City:       [________________]              │
│ Province:   [Dropdown ▼]                   │
│ Postal Code:[____]                          │
│                                             │
│ [Continue →]                                │
└─────────────────────────────────────────────┘
```

**Screen 2: Coverage Selection**
```
Choose Your Coverage
┌─────────────────────────────────────────────┐
│ How much coverage do you need?              │
│                                             │
│ ○ R10,000  (R45/month)  ← Most Popular     │
│ ○ R25,000  (R98/month)                     │
│ ○ R50,000  (R185/month)                    │
│ ○ R75,000  (R265/month)                    │
│ ○ R100,000 (R340/month)                    │
│ ○ Custom amount: R[_____]                  │
│                                             │
│ Payment method:                             │
│ ○ Debit Order (Recommended)                │
│ ○ Cash Collection                           │
│                                             │
│ [Continue →]                                │
└─────────────────────────────────────────────┘
```

**Screen 3: Health Questions (Simple)**
```
Quick Health Check
┌─────────────────────────────────────────────┐
│ Are you currently in good health?           │
│ ○ Yes, I'm healthy                          │
│ ○ I have some health concerns               │
│                                             │
│ [If "health concerns" selected:]            │
│ ☐ Taking chronic medication                 │
│ ☐ Recent hospitalization                    │
│ ☐ Heart problems                            │
│ ☐ Cancer treatment                          │
│ ☐ Diabetes                                  │
│ ☐ Other: [____________]                     │
│                                             │
│ Do you smoke? ○ Yes ○ No                    │
│                                             │
│ [Continue →]                                │
└─────────────────────────────────────────────┘
```

**Screen 4: Beneficiaries**
```
Who gets the money?
┌─────────────────────────────────────────────┐
│ Primary Beneficiary                         │
│ Name:      [________________]               │
│ ID Number: [_____________]                  │
│ Relation:  [Dropdown ▼]                    │
│ Share:     [100]% (can split between multiple)│
│ Mobile:    [+27 ___________]                │
│                                             │
│ + Add Another Beneficiary                   │
│                                             │
│ Backup Beneficiary (Optional)              │
│ Name:      [________________]               │
│ ID Number: [_____________]                  │
│                                             │
│ [Continue →]                                │
└─────────────────────────────────────────────┘
```

**Screen 5: Payment Setup**
```
Set Up Payment
┌─────────────────────────────────────────────┐
│ Debit Order Details                         │
│ Bank:           [Dropdown ▼]               │
│ Account Type:   ○ Cheque ○ Savings         │
│ Account Number: [________________]          │
│ Branch Code:    [______] (Auto-lookup)     │
│                                             │
│ Collection Date: [1st ▼] of each month     │
│                                             │
│ ☐ I authorize debit order collection       │
│ ☐ I agree to terms and conditions          │
│                                             │
│ [Complete Application →]                    │
└─────────────────────────────────────────────┘
```

**Screen 6: Summary & Submit**
```
Review Your Application
┌─────────────────────────────────────────────┐
│ Customer: John Smith (8501015009087)        │
│ Coverage: R25,000 death benefit             │
│ Premium:  R98 per month                     │
│ Payment:  Debit order on 1st               │
│                                             │
│ Beneficiary: Mary Smith (Wife, 100%)       │
│                                             │
│ 📱 SMS will be sent to confirm             │
│ 📧 Email with policy documents             │
│                                             │
│ [Submit Application] [← Go Back]            │
└─────────────────────────────────────────────┘
```

### 2. Existing Customer Workflow

#### Customer Search Interface
```
Find Your Customer
┌─────────────────────────────────────────────┐
│ Search by:                                  │
│ ○ ID Number:    [_____________] [Search]    │
│ ○ Policy Number:[__________] [Search]       │
│ ○ Name:         [__________] [Search]       │
│ ○ Mobile:       [__________] [Search]       │
│                                             │
│ Recent Customers:                           │
│ • John Smith - 8501015009087               │
│ • Mary Johnson - 7806123456789             │
│ • Peter van Wyk - 6905084321098            │
│                                             │
│ Quick Actions:                              │
│ • Customers due for FICA review            │
│ • Policies in grace period                  │
│ • Outstanding premium payments              │
└─────────────────────────────────────────────┘
```

#### Customer Profile Dashboard
```
John Smith - 8501015009087
┌─────────────────────────────────────────────┐
│ 👤 Personal Info    📞 +27 82 123 4567     │
│ Age: 39 Male        📧 john@email.com      │
│ 📍 123 Main St, Cape Town, WC             │
│                                             │
│ Active Policies:                            │
│ ┌─────────────────┐ ┌─────────────────┐    │
│ │ FUN20240001     │ │ + Add New       │    │
│ │ R25,000         │ │   Policy        │    │
│ │ R98/month ✅    │ │                 │    │
│ │ [Manage]        │ │                 │    │
│ └─────────────────┘ └─────────────────┘    │
│                                             │
│ Quick Actions:                              │
│ • Update Personal Details                   │
│ • View Payment History                      │
│ • Download Certificates                     │
│ • Submit Claim                              │
│ • Schedule FICA Review                      │
└─────────────────────────────────────────────┘
```

### 3. Claims Workflow

#### Claims Dashboard
```
Claims Management
┌─────────────────────────────────────────────┐
│ 🚨 Urgent Claims (2)                       │
│ • FUN20240001 - Overdue (5 days)          │
│ • FUN20240089 - Missing docs (3 days)     │
│                                             │
│ 📋 Today's Tasks (4)                       │
│ • Review medical reports (2)               │
│ • Approve payments (1)                     │
│ • Request additional docs (1)              │
│                                             │
│ ⚡ Quick Actions:                           │
│ ┌─────────────┐ ┌─────────────┐           │
│ │ 🆕 New Claim │ │ 📤 Bulk     │           │
│ │             │ │   Import    │           │
│ └─────────────┘ └─────────────┘           │
│                                             │
│ Recent Claims:                              │
│ • CLM001 - Approved R25k (2 days ago)     │
│ • CLM002 - Under review (5 days ago)      │
└─────────────────────────────────────────────┘
```

#### New Claim Workflow
**Screen 1: Claim Basics**
```
New Death Claim
┌─────────────────────────────────────────────┐
│ Policy Information                          │
│ Policy Number: [__________] [Search 🔍]     │
│                                             │
│ [Auto-populated after search:]             │
│ Policyholder: John Smith                    │
│ ID Number: 8501015009087                    │
│ Death Benefit: R25,000                      │
│ Premium Status: ✅ Up to date              │
│                                             │
│ Date of Death: [DD/MM/YYYY] [📅]           │
│ Cause of Death:                             │
│ ○ Natural causes                            │
│ ○ Accident                                  │
│ ○ Suicide (after 24 months)                │
│ ○ Other: [____________]                     │
│                                             │
│ [Continue →]                                │
└─────────────────────────────────────────────┘
```

**Screen 2: Required Documents**
```
Upload Documents
┌─────────────────────────────────────────────┐
│ Required Documents:                         │
│ ✅ Death Certificate (DHA-1663)            │
│    📎 death_cert_john_smith.pdf            │
│                                             │
│ ❌ ID Copy of Deceased                     │
│    [📤 Upload File] or [📷 Take Photo]     │
│                                             │
│ ❌ Beneficiary ID & Banking Details        │
│    [📤 Upload File] or [📷 Take Photo]     │
│                                             │
│ Optional Documents:                         │
│ ⭕ Police Report (if unnatural death)      │
│ ⭕ Medical Report                          │
│                                             │
│ Progress: 1 of 3 required docs ▓░░         │
│                                             │
│ [Continue When Ready →]                     │
└─────────────────────────────────────────────┘
```

### 4. Bulk Operations

#### Bulk Import Dashboard
```
Bulk Operations
┌─────────────────────────────────────────────┐
│ What would you like to import?              │
│                                             │
│ ┌─────────────────┐ ┌─────────────────┐    │
│ │ 👥 New Customers │ │ 📋 Policy       │    │
│ │                 │ │   Applications  │    │
│ │ Upload CSV with │ │                 │    │
│ │ customer details│ │ Bulk policy     │    │
│ │                 │ │ creation        │    │
│ └─────────────────┘ └─────────────────┘    │
│                                             │
│ ┌─────────────────┐ ┌─────────────────┐    │
│ │ 💰 Claims       │ │ 💳 Premium      │    │
│ │                 │ │   Payments      │    │
│ │ Bulk claim      │ │                 │    │
│ │ submissions     │ │ Payment         │    │
│ │                 │ │ allocations     │    │
│ └─────────────────┘ └─────────────────┘    │
│                                             │
│ Recent Imports:                             │
│ • 25 customers imported (2 hours ago) ✅   │
│ • 12 claims uploaded (yesterday) ✅        │
│ • 5 payments failed (yesterday) ❌         │
└─────────────────────────────────────────────┘
```

#### Bulk Customer Import
```
Import Customers
┌─────────────────────────────────────────────┐
│ Step 1: Download Template                   │
│ [📥 Download CSV Template]                  │
│                                             │
│ Required fields: ID Number, First Name,    │
│ Last Name, Mobile, Email, Address...       │
│                                             │
│ Step 2: Upload Your File                    │
│ [📤 Choose File] customer_data.csv         │
│                                             │
│ Step 3: Review & Import                     │
│ ✅ 45 customers ready to import            │
│ ❌ 3 errors found (duplicate IDs)          │
│                                             │
│ [View Errors] [Import Valid Records]       │
│                                             │
│ Progress: Validating... ▓▓▓▓▓▓░░░░ 67%     │
└─────────────────────────────────────────────┘
```

## Mobile-Optimized Interface

### Mobile Dashboard (Stacked Cards)
```
┌─────────────────────┐
│     📱 Insurr       │
│                     │
│ 🔔 3 notifications  │
├─────────────────────┤
│ 🏠 New Customer     │
│ Quick application   │
│ [Tap to start →]    │
├─────────────────────┤
│ 👤 Find Customer    │
│ Search existing     │
│ [Tap to search →]   │
├─────────────────────┤
│ 💰 Process Claim    │
│ Death benefits      │
│ [Tap to start →]    │
├─────────────────────┤
│ 📊 My Dashboard     │
│ Reports & stats     │
│ [View details →]    │
└─────────────────────┘
```

### Mobile Form Design
- **Single Column Layout**: One field per row
- **Large Touch Targets**: Minimum 44px height
- **Auto-Focus**: Move to next field automatically
- **Contextual Keyboards**: Numeric for ID numbers, email for email fields
- **Progress Indicators**: Show step X of Y
- **Save Progress**: Auto-save as user types

## Progressive Web App Features

### Offline Capability
- **Customer Lookup**: Cache recent customers for offline access
- **Form Drafts**: Save incomplete applications locally
- **Photo Capture**: Take photos of documents offline
- **Sync When Online**: Upload when connection restored

### Push Notifications
- **Claim Approvals**: Notify when claims are ready for payment
- **FICA Reviews**: Remind when customer reviews are due
- **System Updates**: Important regulatory changes
- **Daily Summary**: End-of-day performance stats

## Error Handling & Validation

### Real-Time Validation
```
ID Number: [8501015009087] ✅ Valid SA ID
Mobile:    [082123456]     ❌ Too short (need 10 digits)
Email:     [john@gmail]    ❌ Missing .com
```

### Smart Suggestions
```
Address: [123 main st cape town]
💡 Did you mean: "123 Main Street, Cape Town, WC 8001"?
[Yes, use this] [No, keep typing]
```

### Error Recovery
```
❌ Something went wrong
We couldn't save your application because:
• ID number is already in system
• Bank account number is invalid

What would you like to do?
[Fix these issues] [Save as draft] [Start over]
```

## Accessibility Features

### Screen Reader Support
- **Semantic HTML**: Proper heading structure, form labels
- **ARIA Labels**: Descriptive labels for complex interactions
- **Keyboard Navigation**: Tab through all interactive elements
- **Skip Links**: Jump to main content

### Visual Accessibility
- **High Contrast**: Dark mode and high contrast themes
- **Large Text**: Scalable fonts up to 200%
- **Color Independence**: Don't rely solely on color for meaning
- **Clear Icons**: Recognizable symbols with text labels

## Performance Optimization

### Fast Loading
- **Critical CSS**: Inline above-the-fold styles
- **Image Optimization**: WebP format, lazy loading
- **Code Splitting**: Load only needed JavaScript
- **Service Worker**: Cache static assets

### Smooth Interactions
- **Optimistic Updates**: Show changes immediately
- **Skeleton Screens**: Show layout while loading
- **Micro-Animations**: Subtle feedback for actions
- **Touch Feedback**: Visual response to taps

## Integration Points

### External Systems
- **Banking APIs**: Real-time account validation
- **ID Verification**: Home Affairs database lookup
- **SMS Gateway**: Instant notifications
- **Email Service**: Document delivery
- **Document Storage**: Secure cloud storage

### Internal Systems
- **CRM Integration**: Customer communication history
- **Accounting System**: Premium and claim payments
- **Reporting Engine**: Regulatory compliance reports
- **Audit Trail**: Complete action logging

## Success Metrics

### User Experience
- **Task Completion Rate**: >95% for new applications
- **Time to Complete**: <5 minutes for basic policy
- **Error Rate**: <2% validation errors
- **User Satisfaction**: >4.5/5 rating

### Business Metrics
- **Conversion Rate**: >80% quote to application
- **Agent Productivity**: 50% more policies per day
- **Processing Time**: 75% reduction in manual work
- **Customer Retention**: 10% improvement

## Implementation Phases

### Phase 1: Core Workflows (MVP)
- New customer application
- Customer search and management
- Basic claims processing
- Simple reporting

### Phase 2: Enhanced Features
- Bulk operations
- Mobile optimization
- Offline capability
- Advanced reporting

### Phase 3: Advanced Features
- AI-powered underwriting
- Predictive analytics
- Advanced bulk operations
- Third-party integrations

This specification ensures the Insurr platform provides an extremely simple, intuitive user experience while maintaining full ACORD compliance and South African regulatory requirements.