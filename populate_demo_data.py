#!/usr/bin/env python
"""
Script to populate the database with demo data for Insurr Platform
"""

import os
import django
from datetime import datetime, timedelta, date
from decimal import Decimal
from django.contrib.auth.models import User

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.development')
django.setup()

from apps.policies.models import PolicyType, PolicyHolder, Policy, PolicyBeneficiary
from apps.claims.models import ClaimType, Claim
from apps.payments.models import PaymentMethod, PaymentGateway
from apps.documents.models import DocumentType
from apps.notifications.models import NotificationTemplate


def create_policy_types():
    """Create sample policy types"""
    policy_types_data = [
        {
            'name': 'Term Life Insurance',
            'category': 'life',
            'description': 'Basic term life insurance coverage',
            'base_premium_rate': Decimal('0.0025'),
            'minimum_coverage': Decimal('50000'),
            'maximum_coverage': Decimal('2000000'),
        },
        {
            'name': 'Whole Life Insurance',
            'category': 'life',
            'description': 'Permanent life insurance with cash value',
            'base_premium_rate': Decimal('0.0080'),
            'minimum_coverage': Decimal('100000'),
            'maximum_coverage': Decimal('5000000'),
        },
        {
            'name': 'Individual Health Insurance',
            'category': 'health',
            'description': 'Comprehensive individual health coverage',
            'base_premium_rate': Decimal('0.0150'),
            'minimum_coverage': Decimal('25000'),
            'maximum_coverage': Decimal('500000'),
        },
        {
            'name': 'Auto Insurance - Comprehensive',
            'category': 'auto',
            'description': 'Full coverage auto insurance',
            'base_premium_rate': Decimal('0.0300'),
            'minimum_coverage': Decimal('100000'),
            'maximum_coverage': Decimal('1000000'),
        },
        {
            'name': 'Homeowner Insurance',
            'category': 'home',
            'description': 'Comprehensive homeowner coverage',
            'base_premium_rate': Decimal('0.0040'),
            'minimum_coverage': Decimal('200000'),
            'maximum_coverage': Decimal('3000000'),
        }
    ]
    
    print("Creating policy types...")
    for data in policy_types_data:
        policy_type, created = PolicyType.objects.get_or_create(
            name=data['name'],
            defaults=data
        )
        if created:
            print(f"  ✓ Created: {policy_type.name}")
        else:
            print(f"  → Exists: {policy_type.name}")


def create_claim_types():
    """Create sample claim types"""
    claim_types_data = [
        {
            'name': 'Death Benefit Claim',
            'description': 'Claim for life insurance death benefits',
            'required_documents': 'Death Certificate, Policy Document, ID Copy',
            'typical_processing_days': 14,
        },
        {
            'name': 'Medical Expense Claim',
            'description': 'Claim for medical expenses under health insurance',
            'required_documents': 'Medical Bills, Doctor Reports, Prescription Receipts',
            'typical_processing_days': 7,
        },
        {
            'name': 'Auto Accident Claim',
            'description': 'Claim for vehicle damage or injury from auto accident',
            'required_documents': 'Accident Report, Photos, Repair Estimates',
            'typical_processing_days': 21,
        },
        {
            'name': 'Property Damage Claim',
            'description': 'Claim for home or property damage',
            'required_documents': 'Photos, Repair Estimates, Police Report (if applicable)',
            'typical_processing_days': 30,
        }
    ]
    
    print("Creating claim types...")
    for data in claim_types_data:
        claim_type, created = ClaimType.objects.get_or_create(
            name=data['name'],
            defaults=data
        )
        if created:
            print(f"  ✓ Created: {claim_type.name}")
        else:
            print(f"  → Exists: {claim_type.name}")


def create_payment_methods():
    """Create sample payment methods"""
    payment_methods_data = [
        {
            'name': 'Credit Card',
            'method_type': 'credit_card',
            'description': 'Pay using Visa, MasterCard, or American Express',
            'processing_fee_percentage': Decimal('0.0290'),
            'processing_fee_fixed': Decimal('1.50'),
            'min_amount': Decimal('10.00'),
        },
        {
            'name': 'Debit Order',
            'method_type': 'debit_order',
            'description': 'Automatic monthly debit from your bank account',
            'processing_fee_percentage': Decimal('0.0050'),
            'processing_fee_fixed': Decimal('5.00'),
            'min_amount': Decimal('100.00'),
        },
        {
            'name': 'Bank Transfer',
            'method_type': 'bank_transfer',
            'description': 'Direct bank transfer or EFT',
            'processing_fee_percentage': Decimal('0.0000'),
            'processing_fee_fixed': Decimal('0.00'),
            'min_amount': Decimal('50.00'),
        }
    ]
    
    print("Creating payment methods...")
    for data in payment_methods_data:
        payment_method, created = PaymentMethod.objects.get_or_create(
            name=data['name'],
            defaults=data
        )
        if created:
            print(f"  ✓ Created: {payment_method.name}")
        else:
            print(f"  → Exists: {payment_method.name}")


def create_document_types():
    """Create sample document types"""
    document_types_data = [
        {
            'name': 'Identity Document',
            'category': 'identity',
            'description': 'South African ID, passport, or driver\'s license',
            'allowed_extensions': 'pdf,jpg,jpeg,png',
            'max_file_size_mb': 5,
        },
        {
            'name': 'Proof of Income',
            'category': 'financial',
            'description': 'Salary slip, bank statements, or tax returns',
            'allowed_extensions': 'pdf,doc,docx',
            'max_file_size_mb': 10,
        },
        {
            'name': 'Medical Report',
            'category': 'medical',
            'description': 'Medical examination reports and test results',
            'allowed_extensions': 'pdf,jpg,jpeg,png',
            'max_file_size_mb': 15,
            'required_for_claims': True,
        },
        {
            'name': 'Claim Supporting Document',
            'category': 'claim',
            'description': 'Documents supporting insurance claims',
            'allowed_extensions': 'pdf,jpg,jpeg,png,doc,docx',
            'max_file_size_mb': 20,
            'required_for_claims': True,
        }
    ]
    
    print("Creating document types...")
    for data in document_types_data:
        document_type, created = DocumentType.objects.get_or_create(
            name=data['name'],
            defaults=data
        )
        if created:
            print(f"  ✓ Created: {document_type.name}")
        else:
            print(f"  → Exists: {document_type.name}")


def create_notification_templates():
    """Create sample notification templates"""
    templates_data = [
        {
            'name': 'Welcome Email',
            'notification_type': 'policy_created',
            'delivery_method': 'email',
            'subject_template': 'Welcome to Insurr Life Insurance',
            'message_template': 'Dear {name}, your policy {policy_number} has been created successfully.',
        },
        {
            'name': 'Payment Due Reminder',
            'notification_type': 'payment_due',
            'delivery_method': 'email',
            'subject_template': 'Premium Payment Due - {policy_number}',
            'message_template': 'Your premium payment of R{amount} is due on {due_date}.',
        },
        {
            'name': 'Claim Approved',
            'notification_type': 'claim_approved',
            'delivery_method': 'email',
            'subject_template': 'Claim Approved - {claim_number}',
            'message_template': 'Great news! Your claim {claim_number} has been approved for R{amount}.',
        }
    ]
    
    print("Creating notification templates...")
    for data in templates_data:
        template, created = NotificationTemplate.objects.get_or_create(
            notification_type=data['notification_type'],
            delivery_method=data['delivery_method'],
            defaults=data
        )
        if created:
            print(f"  ✓ Created: {template.name}")
        else:
            print(f"  → Exists: {template.name}")


def create_demo_users_and_policies():
    """Create demo policy holders and policies"""
    print("Creating demo users and policies...")
    
    # Sample user data
    demo_users_data = [
        {
            'username': 'john_doe',
            'email': 'john.doe@example.com',
            'first_name': 'John',
            'last_name': 'Doe',
            'policyholder_data': {
                'id_number': '8501015009087',
                'date_of_birth': date(1985, 1, 1),
                'gender': 'M',
                'marital_status': 'married',
                'phone_number': '+27123456789',
                'address_line1': '123 Main Street',
                'city': 'Cape Town',
                'province': 'Western Cape',
                'postal_code': '8001',
                'occupation': 'Software Engineer',
                'annual_income': Decimal('750000'),
            }
        },
        {
            'username': 'jane_smith',
            'email': 'jane.smith@example.com',
            'first_name': 'Jane',
            'last_name': 'Smith',
            'policyholder_data': {
                'id_number': '9003125008084',
                'date_of_birth': date(1990, 3, 12),
                'gender': 'F',
                'marital_status': 'single',
                'phone_number': '+27987654321',
                'address_line1': '456 Oak Avenue',
                'city': 'Johannesburg',
                'province': 'Gauteng',
                'postal_code': '2001',
                'occupation': 'Marketing Manager',
                'annual_income': Decimal('580000'),
            }
        },
        {
            'username': 'mike_wilson',
            'email': 'mike.wilson@example.com',
            'first_name': 'Mike',
            'last_name': 'Wilson',
            'policyholder_data': {
                'id_number': '7512304009081',
                'date_of_birth': date(1975, 12, 30),
                'gender': 'M',
                'marital_status': 'divorced',
                'phone_number': '+27555123456',
                'address_line1': '789 Pine Road',
                'city': 'Durban',
                'province': 'KwaZulu-Natal',
                'postal_code': '4001',
                'occupation': 'Business Owner',
                'annual_income': Decimal('1200000'),
            }
        }
    ]
    
    # Get policy types for creating policies
    term_life = PolicyType.objects.get(name='Term Life Insurance')
    health_insurance = PolicyType.objects.get(name='Individual Health Insurance')
    auto_insurance = PolicyType.objects.get(name='Auto Insurance - Comprehensive')
    
    for user_data in demo_users_data:
        # Create user
        user, user_created = User.objects.get_or_create(
            username=user_data['username'],
            defaults={
                'email': user_data['email'],
                'first_name': user_data['first_name'],
                'last_name': user_data['last_name'],
            }
        )
        
        if user_created:
            user.set_password('demo123')  # Set a default password for demo
            user.save()
            print(f"  ✓ Created user: {user.username}")
        else:
            print(f"  → Exists user: {user.username}")
        
        # Create policy holder
        policy_holder, ph_created = PolicyHolder.objects.get_or_create(
            user=user,
            defaults=user_data['policyholder_data']
        )
        
        if ph_created:
            print(f"  ✓ Created policy holder: {policy_holder.policy_number}")
        else:
            print(f"  → Exists policy holder: {policy_holder.policy_number}")
        
        # Create sample policies for each user
        policies_to_create = [
            {
                'policy_type': term_life,
                'coverage_amount': Decimal('500000'),
                'payment_frequency': 'monthly',
                'start_date': date.today() - timedelta(days=365),
                'end_date': date.today() + timedelta(days=365 * 9),  # 10-year term
            },
            {
                'policy_type': health_insurance,
                'coverage_amount': Decimal('150000'),
                'payment_frequency': 'monthly',
                'start_date': date.today() - timedelta(days=180),
                'end_date': date.today() + timedelta(days=365),
            }
        ]
        
        for policy_data in policies_to_create:
            policy_data['policy_holder'] = policy_holder
            policy_data['next_premium_due'] = date.today() + timedelta(days=30)
            policy_data['status'] = 'active'
            
            policy, p_created = Policy.objects.get_or_create(
                policy_holder=policy_holder,
                policy_type=policy_data['policy_type'],
                defaults=policy_data
            )
            
            if p_created:
                print(f"    ✓ Created policy: {policy.policy_number}")
                
                # Create a beneficiary for life insurance policies
                if policy.policy_type.category == 'life':
                    beneficiary_data = {
                        'policy': policy,
                        'first_name': 'Sarah',
                        'last_name': f"{user.last_name}-Beneficiary",
                        'id_number': '8505050009088',
                        'relationship': 'spouse',
                        'percentage': Decimal('100.00'),
                        'phone_number': '+27111222333',
                        'email': f'sarah.{user.last_name.lower()}@example.com',
                        'address': policy_holder.address_line1,
                    }
                    
                    beneficiary, b_created = PolicyBeneficiary.objects.get_or_create(
                        policy=policy,
                        id_number=beneficiary_data['id_number'],
                        defaults=beneficiary_data
                    )
                    
                    if b_created:
                        print(f"      ✓ Created beneficiary: {beneficiary.full_name}")
            else:
                print(f"    → Exists policy: {policy.policy_number}")


def create_payment_gateways():
    """Create sample payment gateways"""
    gateways_data = [
        {
            'name': 'PayGate Test Gateway',
            'gateway_type': 'paygate',
            'api_endpoint': 'https://secure.paygate.co.za/payweb3/process.trans',
            'merchant_id': 'TEST_MERCHANT_ID',
            'merchant_key': 'TEST_MERCHANT_KEY',
            'test_mode': True,
            'supported_currencies': 'ZAR',
        }
    ]
    
    print("Creating payment gateways...")
    for data in gateways_data:
        gateway, created = PaymentGateway.objects.get_or_create(
            name=data['name'],
            defaults=data
        )
        if created:
            print(f"  ✓ Created: {gateway.name}")
        else:
            print(f"  → Exists: {gateway.name}")


def main():
    """Main function to populate demo data"""
    print("🚀 Starting demo data population for Insurr Platform...")
    print("=" * 60)
    
    try:
        create_policy_types()
        print()
        create_claim_types()
        print()
        create_payment_methods()
        print()
        create_document_types()
        print()
        create_notification_templates()
        print()
        create_payment_gateways()
        print()
        create_demo_users_and_policies()
        
        print()
        print("=" * 60)
        print("✅ Demo data population completed successfully!")
        print()
        print("Demo users created (username/password):")
        print("  • john_doe / demo123")
        print("  • jane_smith / demo123") 
        print("  • mike_wilson / demo123")
        print()
        print("Admin user:")
        print("  • admin / admin123")
        
    except Exception as e:
        print(f"❌ Error populating demo data: {e}")
        raise


if __name__ == "__main__":
    main()