"""
Bulk Operations for Insurr Platform
Handles bulk import/export of customers, policies, and claims
"""

import csv
import io
import json
from datetime import datetime, timedelta
from decimal import Decimal
from typing import List, Dict, Any, Tuple

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from django.utils import timezone
from django.core.exceptions import ValidationError

from apps.policies.models_sa import (
    SAFuneralPolicyHolder, SAFuneralPolicy, SAFuneralBeneficiary,
    SAPaymentMethod, SAHealthQuestionnaire, SAFuneralPolicyType,
    validate_sa_id_number
)


@login_required
def bulk_operations_dashboard(request):
    """Main bulk operations dashboard"""
    
    # Get recent import history
    recent_imports = []  # Would come from an ImportLog model
    
    # Statistics
    stats = {
        'total_customers': SAFuneralPolicyHolder.objects.count(),
        'total_policies': SAFuneralPolicy.objects.count(),
        'active_policies': SAFuneralPolicy.objects.filter(policy_status='active').count(),
        'pending_claims': SAFuneralPolicy.objects.filter(
            claim_status__in=['submitted', 'investigating']
        ).count(),
    }
    
    context = {
        'recent_imports': recent_imports,
        'stats': stats,
    }
    
    return render(request, 'dashboard/bulk_operations/dashboard.html', context)


@login_required
def bulk_import_customers(request):
    """Bulk import customers from CSV"""
    
    if request.method == 'POST':
        if 'download_template' in request.POST:
            return download_customer_template()
        
        csv_file = request.FILES.get('csv_file')
        if not csv_file:
            messages.error(request, 'Please select a CSV file to upload')
            return render(request, 'dashboard/bulk_operations/import_customers.html')
        
        try:
            # Process the CSV file
            result = process_customer_csv(csv_file, request.user)
            
            if result['errors']:
                # Show validation errors
                return render(request, 'dashboard/bulk_operations/import_customers.html', {
                    'validation_errors': result['errors'],
                    'valid_customers': result['valid_customers'],
                    'csv_data': result['csv_data'],
                })
            else:
                # Import valid customers
                imported_count = import_valid_customers(result['valid_customers'], request.user)
                messages.success(
                    request, 
                    f'Successfully imported {imported_count} customers'
                )
                return redirect('dashboard:bulk_operations')
                
        except Exception as e:
            messages.error(request, f'Error processing CSV file: {str(e)}')
    
    return render(request, 'dashboard/bulk_operations/import_customers.html')


@login_required
def bulk_import_policies(request):
    """Bulk import policies from CSV"""
    
    if request.method == 'POST':
        if 'download_template' in request.POST:
            return download_policy_template()
        
        csv_file = request.FILES.get('csv_file')
        if not csv_file:
            messages.error(request, 'Please select a CSV file to upload')
            return render(request, 'dashboard/bulk_operations/import_policies.html')
        
        try:
            result = process_policy_csv(csv_file, request.user)
            
            if result['errors']:
                return render(request, 'dashboard/bulk_operations/import_policies.html', {
                    'validation_errors': result['errors'],
                    'valid_policies': result['valid_policies'],
                    'csv_data': result['csv_data'],
                })
            else:
                imported_count = import_valid_policies(result['valid_policies'], request.user)
                messages.success(
                    request, 
                    f'Successfully imported {imported_count} policies'
                )
                return redirect('dashboard:bulk_operations')
                
        except Exception as e:
            messages.error(request, f'Error processing CSV file: {str(e)}')
    
    return render(request, 'dashboard/bulk_operations/import_policies.html')


@login_required
def bulk_import_claims(request):
    """Bulk import claims from CSV"""
    
    if request.method == 'POST':
        if 'download_template' in request.POST:
            return download_claims_template()
        
        csv_file = request.FILES.get('csv_file')
        if not csv_file:
            messages.error(request, 'Please select a CSV file to upload')
            return render(request, 'dashboard/bulk_operations/import_claims.html')
        
        try:
            result = process_claims_csv(csv_file, request.user)
            
            if result['errors']:
                return render(request, 'dashboard/bulk_operations/import_claims.html', {
                    'validation_errors': result['errors'],
                    'valid_claims': result['valid_claims'],
                    'csv_data': result['csv_data'],
                })
            else:
                imported_count = import_valid_claims(result['valid_claims'], request.user)
                messages.success(
                    request, 
                    f'Successfully imported {imported_count} claims'
                )
                return redirect('dashboard:bulk_operations')
                
        except Exception as e:
            messages.error(request, f'Error processing CSV file: {str(e)}')
    
    return render(request, 'dashboard/bulk_operations/import_claims.html')


def download_customer_template():
    """Download CSV template for customer import"""
    
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="customer_import_template.csv"'
    
    writer = csv.writer(response)
    
    # Headers
    writer.writerow([
        'first_name',
        'last_name', 
        'sa_id_number',
        'primary_mobile',
        'email',
        'physical_address_line1',
        'physical_address_line2',
        'physical_suburb',
        'physical_city',
        'physical_province',
        'physical_postal_code',
        'postal_different',
        'postal_address_line1',
        'postal_address_line2', 
        'postal_suburb',
        'postal_city',
        'postal_province',
        'postal_postal_code',
        'occupation',
        'monthly_income',
        'next_of_kin_name',
        'next_of_kin_relationship',
        'next_of_kin_mobile',
        'preferred_language',
        'preferred_contact_method',
        'marketing_consent',
    ])
    
    # Sample data
    writer.writerow([
        'John',
        'Smith',
        '8501015009087',
        '+27821234567',
        'john.smith@email.com',
        '123 Main Street',
        'Unit 4',
        'Gardens',
        'Cape Town',
        'WC',
        '8001',
        'False',
        '',
        '',
        '',
        '',
        '',
        '',
        'Teacher',
        '25000',
        'Mary Smith',
        'spouse',
        '+27829876543',
        'en',
        'sms',
        'True',
    ])
    
    writer.writerow([
        'Sarah',
        'Johnson',
        '7506123456789',
        '+27823456789',
        'sarah.j@email.com',
        '456 Oak Avenue',
        '',
        'Rosebank',
        'Johannesburg',
        'GP',
        '2196',
        'True',
        'PO Box 123',
        '',
        'Rosebank',
        'Johannesburg',
        'GP',
        '2196',
        'Nurse',
        '18000',
        'Peter Johnson',
        'child',
        '+27827654321',
        'af',
        'call',
        'False',
    ])
    
    return response


def download_policy_template():
    """Download CSV template for policy import"""
    
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="policy_import_template.csv"'
    
    writer = csv.writer(response)
    
    # Headers
    writer.writerow([
        'customer_id_number',
        'product_code',
        'sum_assured',
        'premium_frequency',
        'application_date',
        'risk_commencement_date',
        'agent_code',
        'agent_name',
        'beneficiary_1_name',
        'beneficiary_1_id',
        'beneficiary_1_relationship',
        'beneficiary_1_percentage',
        'beneficiary_1_mobile',
        'beneficiary_2_name',
        'beneficiary_2_id',
        'beneficiary_2_relationship',
        'beneficiary_2_percentage',
        'beneficiary_2_mobile',
        'payment_method',
        'bank_name',
        'account_number',
        'branch_code',
        'account_type',
        'debit_order_day',
        'health_tobacco_use',
        'health_chronic_medication',
        'health_recent_hospitalization',
    ])
    
    # Sample data
    writer.writerow([
        '8501015009087',
        'FUN-BASIC-001',
        '25000',
        'monthly',
        '2024-01-15',
        '2024-01-15',
        'AGT001',
        'Agent Name',
        'Mary Smith',
        '8206127890123',
        'spouse',
        '100',
        '+27829876543',
        '',
        '',
        '',
        '',
        '',
        'debit_order',
        'FNB',
        '62123456789',
        '250655',
        'current',
        '1',
        'False',
        'False',
        'False',
    ])
    
    return response


def download_claims_template():
    """Download CSV template for claims import"""
    
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="claims_import_template.csv"'
    
    writer = csv.writer(response)
    
    # Headers
    writer.writerow([
        'policy_number',
        'date_of_death',
        'cause_of_death',
        'claim_amount',
        'claimant_name',
        'claimant_id_number',
        'claimant_relationship',
        'claimant_mobile',
        'claimant_bank_name',
        'claimant_account_number',
        'claimant_branch_code',
        'death_certificate_reference',
        'police_case_number',
        'notes',
    ])
    
    # Sample data
    writer.writerow([
        'FUN20240001',
        '2024-02-15',
        'natural',
        '25000',
        'Mary Smith',
        '8206127890123',
        'spouse',
        '+27829876543',
        'FNB',
        '62987654321',
        '250655',
        'DHA-1663-2024-12345',
        '',
        'Natural death, waiting period satisfied',
    ])
    
    return response


def process_customer_csv(csv_file, user) -> Dict[str, Any]:
    """Process and validate customer CSV file"""
    
    try:
        # Read CSV content
        csv_content = csv_file.read().decode('utf-8')
        csv_reader = csv.DictReader(io.StringIO(csv_content))
        
        valid_customers = []
        errors = []
        csv_data = []
        
        for row_num, row in enumerate(csv_reader, start=2):  # Start at 2 for header
            csv_data.append(row)
            row_errors = []
            
            # Validate required fields
            required_fields = [
                'first_name', 'last_name', 'sa_id_number', 
                'primary_mobile', 'email', 'physical_address_line1',
                'physical_suburb', 'physical_city', 'physical_province',
                'physical_postal_code'
            ]
            
            for field in required_fields:
                if not row.get(field, '').strip():
                    row_errors.append(f'Missing required field: {field}')
            
            # Validate SA ID number
            try:
                validate_sa_id_number(row.get('sa_id_number', '').strip())
            except ValidationError as e:
                row_errors.append(f'Invalid ID number: {e}')
            
            # Check for duplicate ID numbers
            if SAFuneralPolicyHolder.objects.filter(
                sa_id_number=row.get('sa_id_number', '').strip()
            ).exists():
                row_errors.append('Customer with this ID number already exists')
            
            # Validate province
            valid_provinces = [code for code, name in SAFuneralPolicyHolder.SA_PROVINCES]
            if row.get('physical_province', '').strip() not in valid_provinces:
                row_errors.append(f'Invalid province: {row.get("physical_province")}')
            
            # Validate mobile number format
            mobile = row.get('primary_mobile', '').strip()
            if mobile and not (mobile.startswith('+27') or mobile.startswith('0')):
                row_errors.append('Mobile number must start with +27 or 0')
            
            # Validate email format
            email = row.get('email', '').strip()
            if email and '@' not in email:
                row_errors.append('Invalid email format')
            
            if row_errors:
                errors.append({
                    'row': row_num,
                    'errors': row_errors,
                    'data': row
                })
            else:
                valid_customers.append(row)
        
        return {
            'valid_customers': valid_customers,
            'errors': errors,
            'csv_data': csv_data,
        }
        
    except Exception as e:
        raise Exception(f'Error reading CSV file: {str(e)}')


def process_policy_csv(csv_file, user) -> Dict[str, Any]:
    """Process and validate policy CSV file"""
    
    try:
        csv_content = csv_file.read().decode('utf-8')
        csv_reader = csv.DictReader(io.StringIO(csv_content))
        
        valid_policies = []
        errors = []
        csv_data = []
        
        for row_num, row in enumerate(csv_reader, start=2):
            csv_data.append(row)
            row_errors = []
            
            # Check if customer exists
            customer_id = row.get('customer_id_number', '').strip()
            try:
                customer = SAFuneralPolicyHolder.objects.get(sa_id_number=customer_id)
                row['customer'] = customer
            except SAFuneralPolicyHolder.DoesNotExist:
                row_errors.append(f'Customer with ID {customer_id} not found')
            
            # Validate coverage amount
            try:
                sum_assured = Decimal(row.get('sum_assured', '0'))
                if sum_assured < 5000 or sum_assured > 100000:
                    row_errors.append('Coverage amount must be between R5,000 and R100,000')
            except (ValueError, TypeError):
                row_errors.append('Invalid coverage amount')
            
            # Validate product code
            product_code = row.get('product_code', '').strip()
            if not SAFuneralPolicyType.objects.filter(
                product_code=product_code, active=True
            ).exists():
                row_errors.append(f'Invalid or inactive product code: {product_code}')
            
            # Validate dates
            try:
                app_date = datetime.strptime(row.get('application_date', ''), '%Y-%m-%d').date()
                risk_date = datetime.strptime(row.get('risk_commencement_date', ''), '%Y-%m-%d').date()
                
                if risk_date < app_date:
                    row_errors.append('Risk commencement date cannot be before application date')
            except ValueError:
                row_errors.append('Invalid date format (use YYYY-MM-DD)')
            
            # Validate beneficiary percentages
            total_percentage = 0
            beneficiary_count = 0
            for i in range(1, 5):  # Support up to 4 beneficiaries
                ben_name = row.get(f'beneficiary_{i}_name', '').strip()
                if ben_name:
                    beneficiary_count += 1
                    try:
                        percentage = float(row.get(f'beneficiary_{i}_percentage', '0'))
                        total_percentage += percentage
                    except ValueError:
                        row_errors.append(f'Invalid percentage for beneficiary {i}')
            
            if beneficiary_count > 0 and abs(total_percentage - 100) > 0.01:
                row_errors.append(f'Beneficiary percentages must add up to 100% (currently {total_percentage}%)')
            
            if row_errors:
                errors.append({
                    'row': row_num,
                    'errors': row_errors,
                    'data': row
                })
            else:
                valid_policies.append(row)
        
        return {
            'valid_policies': valid_policies,
            'errors': errors,
            'csv_data': csv_data,
        }
        
    except Exception as e:
        raise Exception(f'Error reading CSV file: {str(e)}')


def process_claims_csv(csv_file, user) -> Dict[str, Any]:
    """Process and validate claims CSV file"""
    
    try:
        csv_content = csv_file.read().decode('utf-8')
        csv_reader = csv.DictReader(io.StringIO(csv_content))
        
        valid_claims = []
        errors = []
        csv_data = []
        
        for row_num, row in enumerate(csv_reader, start=2):
            csv_data.append(row)
            row_errors = []
            
            # Check if policy exists
            policy_number = row.get('policy_number', '').strip()
            try:
                policy = SAFuneralPolicy.objects.get(policy_number=policy_number)
                row['policy'] = policy
                
                # Check if policy is active
                if policy.policy_status != 'active':
                    row_errors.append(f'Policy {policy_number} is not active')
                
                # Check if claim already exists
                if policy.claim_submitted_date:
                    row_errors.append(f'Claim already exists for policy {policy_number}')
                    
            except SAFuneralPolicy.DoesNotExist:
                row_errors.append(f'Policy {policy_number} not found')
            
            # Validate date of death
            try:
                death_date = datetime.strptime(row.get('date_of_death', ''), '%Y-%m-%d').date()
                
                # Check if death date is reasonable
                if death_date > timezone.now().date():
                    row_errors.append('Date of death cannot be in the future')
                
                # Check waiting period for natural death
                if 'policy' in row:
                    policy = row['policy']
                    if policy.risk_commencement_date:
                        months_active = (death_date - policy.risk_commencement_date).days / 30.44
                        cause = row.get('cause_of_death', '').lower().strip()
                        
                        if cause == 'natural' and months_active < 6:
                            row_errors.append('Natural death within 6-month waiting period - only premium refund applicable')
                            
            except ValueError:
                row_errors.append('Invalid date of death format (use YYYY-MM-DD)')
            
            # Validate claim amount
            try:
                claim_amount = Decimal(row.get('claim_amount', '0'))
                if 'policy' in row and claim_amount != row['policy'].sum_assured:
                    row_errors.append(f'Claim amount ({claim_amount}) does not match policy amount ({row["policy"].sum_assured})')
            except (ValueError, TypeError):
                row_errors.append('Invalid claim amount')
            
            # Validate cause of death
            valid_causes = ['natural', 'accident', 'suicide', 'other']
            cause = row.get('cause_of_death', '').lower().strip()
            if cause not in valid_causes:
                row_errors.append(f'Invalid cause of death: {cause}. Must be one of: {", ".join(valid_causes)}')
            
            if row_errors:
                errors.append({
                    'row': row_num,
                    'errors': row_errors,
                    'data': row
                })
            else:
                valid_claims.append(row)
        
        return {
            'valid_claims': valid_claims,
            'errors': errors,
            'csv_data': csv_data,
        }
        
    except Exception as e:
        raise Exception(f'Error reading CSV file: {str(e)}')


@transaction.atomic
def import_valid_customers(valid_customers: List[Dict], user) -> int:
    """Import validated customers to database"""
    
    imported_count = 0
    
    for customer_data in valid_customers:
        try:
            # Create Django User if needed (simplified)
            from django.contrib.auth.models import User
            django_user = User.objects.create_user(
                username=customer_data['sa_id_number'],
                email=customer_data['email'],
                first_name=customer_data['first_name'],
                last_name=customer_data['last_name'],
            )
            
            # Create policy holder
            SAFuneralPolicyHolder.objects.create(
                user=django_user,
                first_name=customer_data['first_name'],
                last_name=customer_data['last_name'],
                sa_id_number=customer_data['sa_id_number'],
                primary_mobile=customer_data['primary_mobile'],
                email=customer_data['email'],
                physical_address_line1=customer_data['physical_address_line1'],
                physical_address_line2=customer_data.get('physical_address_line2', ''),
                physical_suburb=customer_data['physical_suburb'],
                physical_city=customer_data['physical_city'],
                physical_province=customer_data['physical_province'],
                physical_postal_code=customer_data['physical_postal_code'],
                postal_different=customer_data.get('postal_different', '').lower() == 'true',
                postal_address_line1=customer_data.get('postal_address_line1', ''),
                postal_address_line2=customer_data.get('postal_address_line2', ''),
                postal_suburb=customer_data.get('postal_suburb', ''),
                postal_city=customer_data.get('postal_city', ''),
                postal_province=customer_data.get('postal_province', ''),
                postal_postal_code=customer_data.get('postal_postal_code', ''),
                occupation=customer_data.get('occupation', 'Not specified'),
                monthly_income=Decimal(customer_data.get('monthly_income', '0') or '0'),
                next_of_kin_name=customer_data.get('next_of_kin_name', 'Not specified'),
                next_of_kin_relationship=customer_data.get('next_of_kin_relationship', 'family'),
                next_of_kin_mobile=customer_data.get('next_of_kin_mobile', customer_data['primary_mobile']),
                preferred_language=customer_data.get('preferred_language', 'en'),
                preferred_contact_method=customer_data.get('preferred_contact_method', 'sms'),
                marketing_consent=customer_data.get('marketing_consent', '').lower() == 'true',
                popi_consent_date=timezone.now(),
                popi_consent_version='1.0',
            )
            
            imported_count += 1
            
        except Exception as e:
            # Log error but continue with other customers
            print(f'Error importing customer {customer_data.get("sa_id_number")}: {e}')
    
    return imported_count


@transaction.atomic
def import_valid_policies(valid_policies: List[Dict], user) -> int:
    """Import validated policies to database"""
    
    imported_count = 0
    
    for policy_data in valid_policies:
        try:
            customer = policy_data['customer']
            
            # Get or create policy type
            policy_type = SAFuneralPolicyType.objects.get(
                product_code=policy_data['product_code']
            )
            
            # Create policy
            policy = SAFuneralPolicy.objects.create(
                policy_holder=customer,
                policy_type=policy_type,
                sum_assured=Decimal(policy_data['sum_assured']),
                premium_frequency=policy_data.get('premium_frequency', 'monthly'),
                application_date=datetime.strptime(policy_data['application_date'], '%Y-%m-%d').date(),
                risk_commencement_date=datetime.strptime(policy_data['risk_commencement_date'], '%Y-%m-%d').date(),
                premium_commencement_date=datetime.strptime(policy_data['risk_commencement_date'], '%Y-%m-%d').date(),
                next_premium_due=datetime.strptime(policy_data['risk_commencement_date'], '%Y-%m-%d').date() + timedelta(days=30),
                application_status='issued',
                policy_status='active',
                agent_code=policy_data.get('agent_code', user.username),
                agent_name=policy_data.get('agent_name', user.get_full_name()),
                created_by=user,
            )
            
            # Calculate premium (simplified)
            coverage = policy.sum_assured
            monthly_premium = (coverage / 1000) * 4.50  # Base rate
            policy.monthly_premium = monthly_premium
            policy.save()
            
            # Create beneficiaries
            for i in range(1, 5):  # Support up to 4 beneficiaries
                ben_name = policy_data.get(f'beneficiary_{i}_name', '').strip()
                if ben_name:
                    SAFuneralBeneficiary.objects.create(
                        policy=policy,
                        beneficiary_type='primary',
                        first_name=ben_name.split(' ')[0],
                        last_name=' '.join(ben_name.split(' ')[1:]) if ' ' in ben_name else '',
                        sa_id_number=policy_data.get(f'beneficiary_{i}_id', ''),
                        relationship=policy_data.get(f'beneficiary_{i}_relationship', 'other'),
                        percentage_share=Decimal(policy_data.get(f'beneficiary_{i}_percentage', '100')),
                        mobile_number=policy_data.get(f'beneficiary_{i}_mobile', customer.primary_mobile),
                        address_line1=customer.physical_address_line1,
                        suburb=customer.physical_suburb,
                        city=customer.physical_city,
                        province=customer.physical_province,
                        postal_code=customer.physical_postal_code,
                    )
            
            # Create payment method if provided
            payment_method = policy_data.get('payment_method', '').strip()
            if payment_method:
                SAPaymentMethod.objects.create(
                    policy=policy,
                    payment_type=payment_method,
                    is_primary=True,
                    bank_name=policy_data.get('bank_name', ''),
                    account_holder_name=customer.full_name,
                    account_number=policy_data.get('account_number', ''),
                    branch_code=policy_data.get('branch_code', ''),
                    account_type=policy_data.get('account_type', 'current'),
                    debit_order_day=int(policy_data.get('debit_order_day', '1')),
                    setup_date=timezone.now().date(),
                    authorization_date=timezone.now(),
                    active=True,
                )
            
            # Create basic health questionnaire
            SAHealthQuestionnaire.objects.create(
                policy_holder=customer,
                height_cm=170,  # Default
                weight_kg=70,   # Default
                tobacco_use=policy_data.get('health_tobacco_use', '').lower() == 'true',
                chronic_medication=policy_data.get('health_chronic_medication', '').lower() == 'true',
                hospitalized_12months=policy_data.get('health_recent_hospitalization', '').lower() == 'true',
                declaration_signed=True,
                declaration_date=timezone.now(),
            )
            
            imported_count += 1
            
        except Exception as e:
            print(f'Error importing policy for customer {policy_data.get("customer_id_number")}: {e}')
    
    return imported_count


@transaction.atomic
def import_valid_claims(valid_claims: List[Dict], user) -> int:
    """Import validated claims to database"""
    
    imported_count = 0
    
    for claim_data in valid_claims:
        try:
            policy = claim_data['policy']
            
            # Update policy with claim information
            policy.claim_submitted_date = datetime.strptime(claim_data['date_of_death'], '%Y-%m-%d').date()
            policy.claim_amount = Decimal(claim_data['claim_amount'])
            policy.claim_status = 'submitted'
            policy.save()
            
            # You would typically create a separate Claims model here
            # For now, we're just updating the policy
            
            imported_count += 1
            
        except Exception as e:
            print(f'Error importing claim for policy {claim_data.get("policy_number")}: {e}')
    
    return imported_count