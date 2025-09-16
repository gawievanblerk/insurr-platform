# Insurr Platform Demo - Simple Workflows

## Overview
This demo showcases the "What do you want to do today?" interface and simple workflows for the South African funeral insurance platform.

---

## 🏠 **Main Dashboard Demo**

### When you first log in, you see:

```
┌─────────────────────────────────────────────────────────────────────┐
│  📱 Insurr - South African Funeral Insurance                        │
│                                                                     │
│  Good Morning, John! What do you want to do today?                 │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  🚨 URGENT TASKS (2)                                               │
│  ⚠️  3 policies in grace period - Review payment status            │
│  ⚠️  2 overdue claims - Process claims                             │
│                                                                     │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  📊 TODAY'S STATS                                                  │
│  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐                  │
│  │   12    │ │    8    │ │    3    │ │    5    │                  │
│  │New Cust │ │Policies │ │ Claims  │ │FICA Due │                  │
│  └─────────┘ └─────────┘ └─────────┘ └─────────┘                  │
│                                                                     │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  MAIN ACTIONS                                                       │
│  ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐      │
│  │ 🏠 New Customer │ │ 👤 Existing     │ │ 💰 Claims       │      │
│  │                 │ │    Customer     │ │                 │      │
│  │ Add new customer│ │ Find and work   │ │ Process death   │      │
│  │ and create first│ │ with existing   │ │ benefit claims  │      │
│  │ policy          │ │ customers       │ │                 │      │
│  │                 │ │                 │ │ • New Claim     │      │
│  │ • Start App     │ │ • Search Cust   │ │ • Pending (3)   │      │
│  │ • Import Data   │ │ • Recent Cust   │ │ • Review Due    │      │
│  │ • Quick Quote   │ │ • FICA Due      │ │                 │      │
│  └─────────────────┘ └─────────────────┘ └─────────────────┘      │
│                                                                     │
│  ┌─────────────────┐                                               │
│  │ 📊 Reports &    │  QUICK TASKS          RECENT CUSTOMERS        │
│  │    Admin        │  • Search by ID       • John Smith - 5009   │
│  │                 │  • Search by Policy   • Mary Johnson - 6789 │
│  │ View reports    │  • Outstanding Pay    • Peter van Wyk - 1098│
│  │ and admin tasks │  • Renewal Due        • Sarah Williams - 4321│
│  │                 │                                               │
│  │ • Daily Summary │  MY PERFORMANCE                               │
│  │ • Bulk Ops      │  • Policies Sold: 23                        │
│  │ • Regulatory    │  • Commission: R8,450                       │
│  └─────────────────┘  • Satisfaction: 4.8/5                       │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 🆕 **New Customer Workflow Demo**

### Step 1: Choose Your Path
```
┌─────────────────────────────────────────────────────────────────────┐
│  New Customer - Choose Your Path                                   │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  How would you like to add this customer?                          │
│                                                                     │
│  ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐      │
│  │ 🏃‍♂️ Quick Start   │ │ 📝 Full         │ │ 📤 Bulk Import  │      │
│  │                 │ │   Application   │ │                 │      │
│  │ Basic info +    │ │                 │ │ Upload CSV with │      │
│  │ policy          │ │ Complete FICA   │ │ multiple        │      │
│  │                 │ │ documentation   │ │ customers       │      │
│  │ ⏱️ 5 minutes     │ │ ⏱️ 15 minutes    │ │ ⏱️ Bulk process  │      │
│  │                 │ │                 │ │                 │      │
│  │ [Start →]       │ │ [Start →]       │ │ [Upload →]      │      │
│  └─────────────────┘ └─────────────────┘ └─────────────────┘      │
│                                                                     │
│  💡 Tip: Use Quick Start for walk-in customers or phone sales      │
└─────────────────────────────────────────────────────────────────────┘
```

### Step 2: Customer Basics (Quick Start)
```
┌─────────────────────────────────────────────────────────────────────┐
│  New Customer - Personal Information (Step 1 of 6)                 │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ▓▓▓░░░░░░░ 17% Complete                                           │
│                                                                     │
│  PERSONAL INFORMATION                                               │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │ First Name:  [John                    ] (Required)         │    │
│  │ Last Name:   [Smith                   ] (Required)         │    │
│  │ ID Number:   [8501015009087          ] ✅ Valid SA ID      │    │
│  │                                                             │    │
│  │ 💡 Auto-extracted: Male, Age 39, Born 01 Jan 1985         │    │
│  │                                                             │    │
│  │ Mobile:      [+27 82 123 4567        ] (Required)         │    │
│  │ Email:       [john.smith@email.com    ] (Required)         │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                                                                     │
│  ADDRESS (Physical)                                                 │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │ Street:      [123 Main Street        ]                     │    │
│  │ Suburb:      [Gardens                ]                     │    │
│  │ City:        [Cape Town              ]                     │    │
│  │ Province:    [Western Cape     ▼     ] (Required)         │    │
│  │ Postal Code: [8001                   ]                     │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                                                                     │
│  [← Back]                                        [Continue →]       │
└─────────────────────────────────────────────────────────────────────┘
```

### Step 3: Coverage Selection
```
┌─────────────────────────────────────────────────────────────────────┐
│  New Customer - Choose Coverage (Step 2 of 6)                      │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ▓▓▓▓▓▓░░░░ 33% Complete                                           │
│                                                                     │
│  How much coverage does John need?                                  │
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │ ○ R10,000   (R45/month)                                    │    │
│  │ ● R25,000   (R98/month)   ← Most Popular                   │    │
│  │ ○ R50,000   (R185/month)                                   │    │
│  │ ○ R75,000   (R265/month)                                   │    │
│  │ ○ R100,000  (R340/month)                                   │    │
│  │ ○ Custom:   [R___________]                                 │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                                                                     │
│  Payment Method:                                                    │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │ ● Debit Order (Recommended) - Automatic monthly collection │    │
│  │ ○ Cash Payment - Pay at collection points                  │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                                                                     │
│  💡 6-month waiting period for natural death                       │
│  💡 Immediate cover for accidental death                           │
│                                                                     │
│  [← Back]                                        [Continue →]       │
└─────────────────────────────────────────────────────────────────────┘
```

### Step 4: Simple Health Questions
```
┌─────────────────────────────────────────────────────────────────────┐
│  New Customer - Health Questions (Step 3 of 6)                     │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ▓▓▓▓▓▓▓▓▓░ 50% Complete                                           │
│                                                                     │
│  Quick Health Check for John Smith                                 │
│                                                                     │
│  Are you currently in good health?                                 │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │ ● Yes, I'm healthy                                          │    │
│  │ ○ I have some health concerns                               │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                                                                     │
│  Do you smoke or use tobacco?                                      │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │ ● No                                                        │    │
│  │ ○ Yes                                                       │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                                                                     │
│  💡 Simple questions = instant approval!                           │
│  💡 More detailed health questions available for full application  │
│                                                                     │
│  [← Back]                                        [Continue →]       │
└─────────────────────────────────────────────────────────────────────┘
```

### Step 5: Beneficiaries
```
┌─────────────────────────────────────────────────────────────────────┐
│  New Customer - Beneficiaries (Step 4 of 6)                        │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ▓▓▓▓▓▓▓▓▓▓▓▓ 67% Complete                                         │
│                                                                     │
│  Who should receive the R25,000 when John passes away?             │
│                                                                     │
│  PRIMARY BENEFICIARY                                                │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │ Name:        [Mary Smith                ]                   │    │
│  │ ID Number:   [8206127890123            ] ✅ Valid          │    │
│  │ Relationship:[Spouse            ▼      ]                   │    │
│  │ Share:       [100] %                                       │    │
│  │ Mobile:      [+27 82 987 6543          ]                   │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                                                                     │
│  [+ Add Another Beneficiary]                                       │
│                                                                     │
│  BACKUP BENEFICIARY (Optional)                                     │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │ Name:        [David Smith               ]                   │    │
│  │ ID Number:   [0505129876543            ]                   │    │
│  │ Relationship:[Child             ▼      ]                   │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                                                                     │
│  ✅ Total: 100% allocated                                          │
│                                                                     │
│  [← Back]                                        [Continue →]       │
└─────────────────────────────────────────────────────────────────────┘
```

### Step 6: Payment Setup
```
┌─────────────────────────────────────────────────────────────────────┐
│  New Customer - Payment Setup (Step 5 of 6)                        │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ 83% Complete                                      │
│                                                                     │
│  Set up R98 monthly debit order for John Smith                     │
│                                                                     │
│  BANK DETAILS                                                       │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │ Bank:           [First National Bank ▼  ]                  │    │
│  │ Account Type:   ● Cheque  ○ Savings                        │    │
│  │ Account Number: [62123456789            ]                  │    │
│  │ Branch Code:    [250655] ✅ Verified (Rosebank)           │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                                                                     │
│  COLLECTION DETAILS                                                 │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │ Collection Date: [1st ▼] of each month                     │    │
│  │ First Payment:   [R98.00] on 1 March 2024                  │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                                                                     │
│  AUTHORIZATION                                                      │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │ ☑️ I authorize Insurr to collect R98 monthly via debit order│    │
│  │ ☑️ I agree to the terms and conditions                     │    │
│  │ ☑️ I understand the 6-month waiting period                 │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                                                                     │
│  [← Back]                                        [Continue →]       │
└─────────────────────────────────────────────────────────────────────┘
```

### Step 7: Review & Submit
```
┌─────────────────────────────────────────────────────────────────────┐
│  New Customer - Review Application (Step 6 of 6)                   │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ 100% Complete                                  │
│                                                                     │
│  Please review John's application                                  │
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │ 👤 CUSTOMER                                                 │    │
│  │ John Smith (8501015009087)                                  │    │
│  │ +27 82 123 4567 | john.smith@email.com                     │    │
│  │ 123 Main Street, Gardens, Cape Town, WC 8001               │    │
│  │                                                             │    │
│  │ 🛡️ COVERAGE                                                 │    │
│  │ Death Benefit: R25,000                                      │    │
│  │ Monthly Premium: R98.00                                     │    │
│  │ Payment: Debit order on 1st                                │    │
│  │                                                             │    │
│  │ 👥 BENEFICIARIES                                            │    │
│  │ Mary Smith (Spouse) - 100%                                  │    │
│  │ Backup: David Smith (Child)                                 │    │
│  │                                                             │    │
│  │ ⚕️ HEALTH                                                   │    │
│  │ Status: Healthy, Non-smoker                                 │    │
│  │ Underwriting: Approved - Standard rates                     │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                                                                     │
│  📱 SMS confirmation will be sent to +27 82 123 4567               │
│  📧 Policy documents will be emailed                               │
│  💳 First premium collected on 1 March 2024                       │
│                                                                     │
│  [← Go Back]                             [Submit Application]      │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 🔍 **Customer Search Demo**

```
┌─────────────────────────────────────────────────────────────────────┐
│  Find Customer                                                      │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  Search by:                                                         │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │ ● ID Number:    [8501015___________] [🔍 Search]            │    │
│  │ ○ Policy Number:[__________________] [🔍 Search]            │    │
│  │ ○ Name:         [__________________] [🔍 Search]            │    │
│  │ ○ Mobile:       [__________________] [🔍 Search]            │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                                                                     │
│  RECENT CUSTOMERS                                                   │
│  • John Smith - 8501015009087     [View Profile]                   │
│  • Mary Johnson - 7806123456789   [View Profile]                   │
│  • Peter van Wyk - 6905084321098  [View Profile]                   │
│                                                                     │
│  QUICK ACTIONS                                                      │
│  • [Customers due for FICA review (5)]                            │
│  • [Policies in grace period (3)]                                 │
│  • [Outstanding premium payments (12)]                            │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 👤 **Customer Profile Demo**

```
┌─────────────────────────────────────────────────────────────────────┐
│  John Smith - 8501015009087                                        │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  👤 Age: 39, Male        📞 +27 82 123 4567                        │
│  📧 john.smith@email.com 📍 Cape Town, Western Cape                │
│                                                                     │
│  ACTIVE POLICIES                                                    │
│  ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐      │
│  │ FUN20240001     │ │ FUN20240089     │ │ + Add New       │      │
│  │ R25,000         │ │ R50,000         │ │   Policy        │      │
│  │ R98/month ✅    │ │ R185/month ✅   │ │                 │      │
│  │ [Manage]        │ │ [Manage]        │ │ [Create]        │      │
│  └─────────────────┘ └─────────────────┘ └─────────────────┘      │
│                                                                     │
│  QUICK ACTIONS                                                      │
│  ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐      │
│  │ 📝 Update       │ │ 💰 Submit       │ │ 📄 Download     │      │
│  │   Details       │ │   Claim         │ │   Certificates  │      │
│  └─────────────────┘ └─────────────────┘ └─────────────────┘      │
│                                                                     │
│  ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐      │
│  │ 💳 Payment      │ │ 📋 FICA         │ │ 📞 Contact      │      │
│  │   History       │ │   Review        │ │   Customer      │      │
│  └─────────────────┘ └─────────────────┘ └─────────────────┘      │
│                                                                     │
│  RECENT ACTIVITY                                                    │
│  • Premium payment received - R98.00 (2 days ago)                  │
│  • Policy certificate downloaded (1 week ago)                      │
│  • Beneficiary updated - Mary Smith (2 weeks ago)                  │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 📤 **Bulk Operations Demo**

### Bulk Operations Dashboard
```
┌─────────────────────────────────────────────────────────────────────┐
│  Bulk Operations - Import and Export Data                          │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  SYSTEM STATS                                                       │
│  [1,247 Customers] [2,156 Policies] [1,998 Active] [8 Claims]      │
│                                                                     │
│  IMPORT DATA                                                        │
│  ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐      │
│  │ 👥 Import       │ │ 📋 Import       │ │ 💰 Import       │      │
│  │   Customers     │ │   Policies      │ │   Claims        │      │
│  │                 │ │                 │ │                 │      │
│  │ Add multiple    │ │ Create policies │ │ Process claims  │      │
│  │ customers from  │ │ with beneficia- │ │ with death      │      │
│  │ CSV file        │ │ ries & payments │ │ certificates    │      │
│  │                 │ │                 │ │                 │      │
│  │ ✓ Personal info │ │ ✓ Policy details│ │ ✓ Claim amounts │      │
│  │ ✓ Addresses     │ │ ✓ Beneficiaries │ │ ✓ Beneficiaries │      │
│  │ ✓ FICA data     │ │ ✓ Payments      │ │ ✓ Documentation │      │
│  │                 │ │ ✓ Health data   │ │                 │      │
│  │ [Start Import]  │ │ [Start Import]  │ │ [Start Import]  │      │
│  └─────────────────┘ └─────────────────┘ └─────────────────┘      │
│                                                                     │
│  RECENT IMPORTS                                                     │
│  • 25 customers imported (2 hours ago) ✅                          │
│  • 12 policies uploaded (yesterday) ✅                             │
│  • 5 payments failed validation (yesterday) ❌ [View Errors]       │
└─────────────────────────────────────────────────────────────────────┘
```

### Import Process Demo
```
┌─────────────────────────────────────────────────────────────────────┐
│  Import Customers - Step 2: Upload & Validate                      │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  📁 File: customer_data.csv (uploaded)                             │
│  📊 Found: 47 customer records                                     │
│                                                                     │
│  VALIDATION RESULTS                                                 │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │ ✅ 43 customers ready to import                             │    │
│  │ ❌ 4 errors found                                           │    │
│  │                                                             │    │
│  │ ERRORS TO FIX:                                             │    │
│  │ Row 12: Invalid ID number - 8501015009999                  │    │
│  │ Row 18: Duplicate ID - 7806123456789 already exists       │    │
│  │ Row 23: Missing email address                              │    │
│  │ Row 31: Invalid province code - "GT" should be "GP"       │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                                                                     │
│  PREVIEW OF VALID RECORDS                                           │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │ John Smith    | 8501015009087 | +27821234567 | Cape Town   │    │
│  │ Mary Johnson  | 7506123456789 | +27829876543 | Johannesburg│    │
│  │ Peter Mthembu | 6905084321098 | +27837654321 | Durban      │    │
│  │ ... (40 more) ...                                          │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                                                                     │
│  [📥 Download Error Report] [Import 43 Valid Records] [← Back]     │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 💰 **Claims Processing Demo**

```
┌─────────────────────────────────────────────────────────────────────┐
│  Claims Dashboard                                                   │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  🚨 URGENT CLAIMS (2)                                              │
│  • FUN20240001 - Overdue 5 days      [Review Now]                  │
│  • FUN20240089 - Missing docs 3 days [Request Docs]               │
│                                                                     │
│  📋 TODAY'S TASKS (4)                                              │
│  • Review medical reports (2)         [Start Review]               │
│  • Approve payments (1)               [Process Payment]            │
│  • Request additional docs (1)        [Send Request]               │
│                                                                     │
│  ⚡ QUICK ACTIONS                                                   │
│  ┌─────────────────┐ ┌─────────────────┐                          │
│  │ 🆕 New Claim     │ │ 📤 Bulk Import  │                          │
│  │                 │ │   Claims        │                          │
│  │ Submit death    │ │                 │                          │
│  │ benefit claim   │ │ Process multiple│                          │
│  │                 │ │ claims at once  │                          │
│  │ [Start Claim]   │ │ [Upload CSV]    │                          │
│  └─────────────────┘ └─────────────────┘                          │
│                                                                     │
│  RECENT CLAIMS                                                      │
│  • CLM001 - Approved R25,000 (2 days ago) ✅                      │
│  • CLM002 - Under review (5 days ago) ⏳                          │
│  • CLM003 - Awaiting documents (1 week ago) 📄                    │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 📱 **Mobile Interface Demo**

```
┌─────────────────────┐
│     📱 Insurr       │
│                     │
│ 🔔 3 notifications  │
├─────────────────────┤
│                     │
│ What do you want    │
│ to do today?        │
│                     │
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
│ 📊 Quick Stats      │
│ • 12 new today      │
│ • 3 claims pending  │
│ • 5 FICA reviews    │
│ [View all →]        │
├─────────────────────┤
│ ⚡ Quick Actions     │
│ [Search by ID]      │
│ [Recent customers]  │
│ [Outstanding pay]   │
└─────────────────────┘
```

---

## 🎯 **Key Features Demonstrated**

### ✅ **Extremely Simple**
- **One-click actions** for all common tasks
- **Visual progress bars** showing completion
- **Auto-validation** with immediate feedback
- **Smart defaults** to minimize typing

### ✅ **Bulk Operations**
- **CSV templates** with sample data
- **Real-time validation** showing errors and successes
- **Error recovery** with downloadable error reports
- **Progress tracking** for large imports

### ✅ **Mobile Optimized**
- **Touch-friendly** interface design
- **Stacked layout** for small screens
- **Quick actions** accessible with one tap
- **Offline support** for data entry

### ✅ **Error Handling**
- **Clear error messages** with suggestions
- **Visual indicators** (✅ ❌ ⏳) for status
- **Recovery options** (fix, save draft, start over)
- **Contextual help** without overwhelming

### ✅ **South African Compliance**
- **RSA ID validation** with auto-extraction
- **9 provinces** support
- **Debit order** integration
- **FICA compliance** workflows

This demo shows how the platform makes complex insurance processes extremely simple through intuitive workflows and smart automation.
