"""
Simple Dashboard Views - "What do you want to do today?" Interface
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse, HttpResponse
from django.db.models import Q, Count, Sum
from django.utils import timezone
from datetime import datetime, timedelta
import json
import csv
import io

from apps.policies.models_sa import (
    SAFuneralPolicyHolder, SAFuneralPolicy, SAFuneralBeneficiary,
    SAPaymentMethod, SAHealthQuestionnaire, SAFuneralPolicyType
)


@login_required
def dashboard_home(request):
    """Main dashboard - What do you want to do today?"""
    
    # Get user's recent activity and stats
    recent_customers = SAFuneralPolicyHolder.objects.filter(
        created_by=request.user
    ).order_by('-created_at')[:5]
    
    # Today's statistics
    today = timezone.now().date()
    today_stats = {
        'new_customers': SAFuneralPolicyHolder.objects.filter(
            created_at__date=today
        ).count(),
        'new_policies': SAFuneralPolicy.objects.filter(
            application_date=today
        ).count(),
        'claims_pending': SAFuneralPolicy.objects.filter(
            claim_status__in=['submitted', 'investigating']
        ).count(),
        'fica_reviews_due': SAFuneralPolicyHolder.objects.filter(
            is_fica_due_for_review=True
        ).count(),
    }
    
    # Urgent tasks
    urgent_tasks = []
    
    # Grace period policies
    grace_policies = SAFuneralPolicy.objects.filter(
        policy_status='grace_period'
    ).count()
    if grace_policies > 0:
        urgent_tasks.append({
            'type': 'grace_period',
            'count': grace_policies,
            'title': f'{grace_policies} policies in grace period',
            'action': 'Review payment status',
            'url': '/dashboard/grace-period-policies/',
            'priority': 'high'
        })
    
    # Overdue claims
    overdue_claims = SAFuneralPolicy.objects.filter(
        claim_submitted_date__lt=today - timedelta(days=10),
        claim_status__in=['submitted', 'investigating']
    ).count()
    if overdue_claims > 0:
        urgent_tasks.append({
            'type': 'overdue_claims',
            'count': overdue_claims,
            'title': f'{overdue_claims} overdue claims',
            'action': 'Process claims',
            'url': '/dashboard/overdue-claims/',
            'priority': 'high'
        })
    
    context = {
        'recent_customers': recent_customers,
        'today_stats': today_stats,
        'urgent_tasks': urgent_tasks,
        'user': request.user,
    }
    
    return render(request, 'dashboard/home.html', context)


@login_required
def quick_actions(request):
    """Quick actions modal/overlay"""
    action = request.GET.get('action')
    
    if action == 'search_customer':
        return render(request, 'dashboard/modals/quick_search.html')
    elif action == 'new_quote':
        return render(request, 'dashboard/modals/quick_quote.html')
    elif action == 'recent_customers':
        recent = SAFuneralPolicyHolder.objects.order_by('-updated_at')[:10]
        return render(request, 'dashboard/modals/recent_customers.html', {
            'customers': recent
        })
    
    return JsonResponse({'error': 'Invalid action'}, status=400)


class NewCustomerWizard:
    """Handles the new customer wizard workflow"""
    
    @login_required
    def start_wizard(request):
        """Step 1: Choose your path"""
        return render(request, 'dashboard/new_customer/choose_path.html')
    
    @login_required
    def quick_start(request):
        """Quick start workflow - Step 1: Customer basics"""
        if request.method == 'POST':
            # Store data in session and move to next step
            customer_data = {
                'first_name': request.POST.get('first_name'),
                'last_name': request.POST.get('last_name'),
                'sa_id_number': request.POST.get('sa_id_number'),
                'primary_mobile': request.POST.get('primary_mobile'),
                'email': request.POST.get('email'),
                'physical_address_line1': request.POST.get('address_line1'),
                'physical_suburb': request.POST.get('suburb'),
                'physical_city': request.POST.get('city'),
                'physical_province': request.POST.get('province'),
                'physical_postal_code': request.POST.get('postal_code'),
            }
            
            # Validate SA ID number
            try:
                from apps.policies.models_sa import validate_sa_id_number
                validate_sa_id_number(customer_data['sa_id_number'])
            except Exception as e:
                messages.error(request, f'Invalid ID number: {e}')
                return render(request, 'dashboard/new_customer/quick_start.html')
            
            request.session['new_customer_wizard'] = customer_data
            return redirect('dashboard:coverage_selection')
        
        # GET request - show form
        provinces = SAFuneralPolicyHolder.SA_PROVINCES
        return render(request, 'dashboard/new_customer/quick_start.html', {
            'provinces': provinces
        })\n    \n    @login_required\n    def coverage_selection(request):\n        \"\"\"Step 2: Coverage selection\"\"\"\n        if 'new_customer_wizard' not in request.session:\n            return redirect('dashboard:new_customer_start')\n        \n        if request.method == 'POST':\n            # Store coverage data\n            wizard_data = request.session['new_customer_wizard']\n            wizard_data.update({\n                'coverage_amount': request.POST.get('coverage_amount'),\n                'custom_amount': request.POST.get('custom_amount'),\n                'payment_method': request.POST.get('payment_method'),\n            })\n            \n            # Calculate premium\n            coverage = float(wizard_data.get('coverage_amount', 0))\n            if wizard_data.get('custom_amount'):\n                coverage = float(wizard_data['custom_amount'])\n            \n            # Simple premium calculation (R4.50 per R1000 coverage base)\n            monthly_premium = (coverage / 1000) * 4.50\n            wizard_data['monthly_premium'] = round(monthly_premium, 2)\n            \n            request.session['new_customer_wizard'] = wizard_data\n            return redirect('dashboard:health_questions')\n        \n        # GET - show coverage options\n        policy_types = SAFuneralPolicyType.objects.filter(active=True)\n        coverage_options = [\n            {'amount': 10000, 'premium': 45},\n            {'amount': 25000, 'premium': 98},\n            {'amount': 50000, 'premium': 185},\n            {'amount': 75000, 'premium': 265},\n            {'amount': 100000, 'premium': 340},\n        ]\n        \n        return render(request, 'dashboard/new_customer/coverage_selection.html', {\n            'coverage_options': coverage_options,\n            'policy_types': policy_types,\n        })\n    \n    @login_required\n    def health_questions(request):\n        \"\"\"Step 3: Simple health questions\"\"\"\n        if 'new_customer_wizard' not in request.session:\n            return redirect('dashboard:new_customer_start')\n        \n        if request.method == 'POST':\n            wizard_data = request.session['new_customer_wizard']\n            wizard_data.update({\n                'health_status': request.POST.get('health_status'),\n                'health_concerns': request.POST.getlist('health_concerns'),\n                'tobacco_use': request.POST.get('tobacco_use') == 'yes',\n                'other_health': request.POST.get('other_health', ''),\n            })\n            \n            request.session['new_customer_wizard'] = wizard_data\n            return redirect('dashboard:beneficiaries')\n        \n        return render(request, 'dashboard/new_customer/health_questions.html')\n    \n    @login_required\n    def beneficiaries(request):\n        \"\"\"Step 4: Beneficiaries\"\"\"\n        if 'new_customer_wizard' not in request.session:\n            return redirect('dashboard:new_customer_start')\n        \n        if request.method == 'POST':\n            wizard_data = request.session['new_customer_wizard']\n            \n            # Handle multiple beneficiaries\n            beneficiaries = []\n            beneficiary_count = int(request.POST.get('beneficiary_count', 1))\n            \n            for i in range(beneficiary_count):\n                ben_data = {\n                    'first_name': request.POST.get(f'ben_{i}_first_name'),\n                    'last_name': request.POST.get(f'ben_{i}_last_name'),\n                    'sa_id_number': request.POST.get(f'ben_{i}_id_number'),\n                    'relationship': request.POST.get(f'ben_{i}_relationship'),\n                    'percentage': float(request.POST.get(f'ben_{i}_percentage', 0)),\n                    'mobile': request.POST.get(f'ben_{i}_mobile'),\n                }\n                if ben_data['first_name']:  # Only add if name provided\n                    beneficiaries.append(ben_data)\n            \n            # Validate percentages add up to 100\n            total_percentage = sum(b['percentage'] for b in beneficiaries)\n            if abs(total_percentage - 100) > 0.01:\n                messages.error(request, f'Beneficiary percentages must add up to 100% (currently {total_percentage}%)')\n                return render(request, 'dashboard/new_customer/beneficiaries.html', {\n                    'beneficiaries': beneficiaries\n                })\n            \n            wizard_data['beneficiaries'] = beneficiaries\n            \n            # Add backup beneficiary if provided\n            backup_name = request.POST.get('backup_first_name')\n            if backup_name:\n                wizard_data['backup_beneficiary'] = {\n                    'first_name': backup_name,\n                    'last_name': request.POST.get('backup_last_name'),\n                    'sa_id_number': request.POST.get('backup_id_number'),\n                }\n            \n            request.session['new_customer_wizard'] = wizard_data\n            return redirect('dashboard:payment_setup')\n        \n        relationships = SAFuneralBeneficiary.RELATIONSHIP_CHOICES\n        return render(request, 'dashboard/new_customer/beneficiaries.html', {\n            'relationships': relationships\n        })\n    \n    @login_required\n    def payment_setup(request):\n        \"\"\"Step 5: Payment setup\"\"\"\n        if 'new_customer_wizard' not in request.session:\n            return redirect('dashboard:new_customer_start')\n        \n        if request.method == 'POST':\n            wizard_data = request.session['new_customer_wizard']\n            wizard_data.update({\n                'bank_name': request.POST.get('bank_name'),\n                'account_type': request.POST.get('account_type'),\n                'account_number': request.POST.get('account_number'),\n                'branch_code': request.POST.get('branch_code'),\n                'debit_order_day': int(request.POST.get('debit_order_day', 1)),\n                'terms_accepted': request.POST.get('terms_accepted') == 'on',\n                'debit_order_auth': request.POST.get('debit_order_auth') == 'on',\n            })\n            \n            if not wizard_data['terms_accepted']:\n                messages.error(request, 'You must accept the terms and conditions')\n                return render(request, 'dashboard/new_customer/payment_setup.html')\n            \n            request.session['new_customer_wizard'] = wizard_data\n            return redirect('dashboard:application_review')\n        \n        banks = SAPaymentMethod.BANK_CHOICES\n        collection_days = list(range(1, 29))  # 1st to 28th\n        \n        return render(request, 'dashboard/new_customer/payment_setup.html', {\n            'banks': banks,\n            'collection_days': collection_days,\n        })\n    \n    @login_required\n    def application_review(request):\n        \"\"\"Step 6: Review and submit\"\"\"\n        if 'new_customer_wizard' not in request.session:\n            return redirect('dashboard:new_customer_start')\n        \n        wizard_data = request.session['new_customer_wizard']\n        \n        if request.method == 'POST':\n            try:\n                # Create the customer and policy\n                policy = create_customer_and_policy(wizard_data, request.user)\n                \n                # Clear wizard data\n                del request.session['new_customer_wizard']\n                \n                messages.success(request, \n                    f'Application submitted successfully! Policy number: {policy.policy_number}')\n                \n                return redirect('dashboard:customer_profile', customer_id=policy.policy_holder.id)\n                \n            except Exception as e:\n                messages.error(request, f'Error creating application: {e}')\n                return render(request, 'dashboard/new_customer/application_review.html', {\n                    'wizard_data': wizard_data\n                })\n        \n        return render(request, 'dashboard/new_customer/application_review.html', {\n            'wizard_data': wizard_data\n        })\n\n\ndef create_customer_and_policy(wizard_data, user):\n    \"\"\"Create customer and policy from wizard data\"\"\"\n    from django.db import transaction\n    \n    with transaction.atomic():\n        # Create policy holder\n        customer = SAFuneralPolicyHolder.objects.create(\n            user=user,  # You might want to create a separate User instance\n            first_name=wizard_data['first_name'],\n            last_name=wizard_data['last_name'],\n            sa_id_number=wizard_data['sa_id_number'],\n            primary_mobile=wizard_data['primary_mobile'],\n            email=wizard_data['email'],\n            physical_address_line1=wizard_data['physical_address_line1'],\n            physical_suburb=wizard_data['physical_suburb'],\n            physical_city=wizard_data['physical_city'],\n            physical_province=wizard_data['physical_province'],\n            physical_postal_code=wizard_data['physical_postal_code'],\n            preferred_language='en',\n            preferred_contact_method='sms',\n            occupation='Not specified',\n            next_of_kin_name=wizard_data.get('beneficiaries', [{}])[0].get('first_name', 'Not specified'),\n            next_of_kin_relationship='family',\n            next_of_kin_mobile=wizard_data.get('beneficiaries', [{}])[0].get('mobile', wizard_data['primary_mobile']),\n        )\n        \n        # Create health questionnaire\n        health = SAHealthQuestionnaire.objects.create(\n            policy_holder=customer,\n            height_cm=170,  # Default values - would be collected in full form\n            weight_kg=70,\n            tobacco_use=wizard_data.get('tobacco_use', False),\n            chronic_medication='chronic_medication' in wizard_data.get('health_concerns', []),\n            hospitalized_12months='hospitalized' in wizard_data.get('health_concerns', []),\n            heart_disease='heart_problems' in wizard_data.get('health_concerns', []),\n            cancer_5years='cancer' in wizard_data.get('health_concerns', []),\n            diabetes='diabetes' in wizard_data.get('health_concerns', []),\n            health_details=wizard_data.get('other_health', ''),\n            declaration_signed=True,\n            declaration_date=timezone.now(),\n        )\n        \n        # Get default policy type\n        policy_type = SAFuneralPolicyType.objects.filter(active=True).first()\n        if not policy_type:\n            # Create a default policy type if none exists\n            policy_type = SAFuneralPolicyType.objects.create(\n                product_code='FUN-BASIC-001',\n                product_name='Basic Funeral Cover',\n                product_description='Standard funeral insurance with 6-month waiting period',\n                underwriting_type='simplified',\n                benefit_type='graded',\n                minimum_coverage=5000,\n                maximum_coverage=100000,\n                natural_death_waiting_months=6,\n                base_monthly_rate_per_thousand=4.50,\n                active=True,\n            )\n        \n        # Create policy\n        coverage_amount = wizard_data.get('custom_amount') or wizard_data['coverage_amount']\n        policy = SAFuneralPolicy.objects.create(\n            policy_holder=customer,\n            policy_type=policy_type,\n            sum_assured=float(coverage_amount),\n            monthly_premium=wizard_data['monthly_premium'],\n            premium_frequency='monthly',\n            application_date=timezone.now().date(),\n            risk_commencement_date=timezone.now().date(),\n            premium_commencement_date=timezone.now().date(),\n            next_premium_due=timezone.now().date() + timedelta(days=30),\n            application_status='submitted',\n            policy_status='active',\n            underwriting_decision='standard',\n            agent_code=user.username if hasattr(user, 'username') else 'SYSTEM',\n            agent_name=user.get_full_name() if hasattr(user, 'get_full_name') else 'System User',\n            created_by=user,\n        )\n        \n        # Create beneficiaries\n        for ben_data in wizard_data.get('beneficiaries', []):\n            SAFuneralBeneficiary.objects.create(\n                policy=policy,\n                beneficiary_type='primary',\n                first_name=ben_data['first_name'],\n                last_name=ben_data['last_name'],\n                sa_id_number=ben_data['sa_id_number'],\n                relationship=ben_data['relationship'],\n                percentage_share=ben_data['percentage'],\n                mobile_number=ben_data['mobile'],\n                address_line1=customer.physical_address_line1,\n                suburb=customer.physical_suburb,\n                city=customer.physical_city,\n                province=customer.physical_province,\n                postal_code=customer.physical_postal_code,\n            )\n        \n        # Create backup beneficiary if provided\n        if 'backup_beneficiary' in wizard_data:\n            backup = wizard_data['backup_beneficiary']\n            SAFuneralBeneficiary.objects.create(\n                policy=policy,\n                beneficiary_type='contingent',\n                first_name=backup['first_name'],\n                last_name=backup['last_name'],\n                sa_id_number=backup['sa_id_number'],\n                relationship='other',\n                percentage_share=100,\n                mobile_number=customer.primary_mobile,\n                address_line1=customer.physical_address_line1,\n                suburb=customer.physical_suburb,\n                city=customer.physical_city,\n                province=customer.physical_province,\n                postal_code=customer.physical_postal_code,\n            )\n        \n        # Create payment method\n        SAPaymentMethod.objects.create(\n            policy=policy,\n            payment_type='debit_order',\n            is_primary=True,\n            bank_name=wizard_data['bank_name'],\n            account_holder_name=customer.full_name,\n            account_number=wizard_data['account_number'],  # Should be encrypted in production\n            branch_code=wizard_data['branch_code'],\n            account_type=wizard_data['account_type'],\n            debit_order_day=wizard_data['debit_order_day'],\n            setup_date=timezone.now().date(),\n            authorization_date=timezone.now(),\n            active=True,\n        )\n        \n        return policy\n\n\n@login_required\ndef customer_search(request):\n    \"\"\"Customer search and management\"\"\"\n    customers = []\n    search_query = request.GET.get('q', '').strip()\n    search_type = request.GET.get('type', 'id')\n    \n    if search_query:\n        if search_type == 'id':\n            customers = SAFuneralPolicyHolder.objects.filter(\n                sa_id_number__icontains=search_query\n            )\n        elif search_type == 'name':\n            customers = SAFuneralPolicyHolder.objects.filter(\n                Q(first_name__icontains=search_query) |\n                Q(last_name__icontains=search_query)\n            )\n        elif search_type == 'mobile':\n            customers = SAFuneralPolicyHolder.objects.filter(\n                primary_mobile__icontains=search_query\n            )\n        elif search_type == 'policy':\n            policies = SAFuneralPolicy.objects.filter(\n                policy_number__icontains=search_query\n            )\n            customers = [p.policy_holder for p in policies]\n    \n    # Recent customers if no search\n    if not search_query:\n        customers = SAFuneralPolicyHolder.objects.order_by('-updated_at')[:20]\n    \n    return render(request, 'dashboard/customer_search.html', {\n        'customers': customers,\n        'search_query': search_query,\n        'search_type': search_type,\n    })\n\n\n@login_required\ndef customer_profile(request, customer_id):\n    \"\"\"Customer profile dashboard\"\"\"\n    customer = get_object_or_404(SAFuneralPolicyHolder, id=customer_id)\n    policies = customer.funeral_policies.all().order_by('-created_at')\n    \n    # Quick stats\n    total_coverage = policies.aggregate(Sum('sum_assured'))['sum_assured__sum'] or 0\n    active_policies = policies.filter(policy_status='active').count()\n    total_premiums = sum(p.monthly_premium for p in policies if p.policy_status == 'active')\n    \n    context = {\n        'customer': customer,\n        'policies': policies,\n        'stats': {\n            'total_coverage': total_coverage,\n            'active_policies': active_policies,\n            'total_premiums': total_premiums,\n        },\n    }\n    \n    return render(request, 'dashboard/customer_profile.html', context)\n\n\n@login_required\ndef ajax_id_lookup(request):\n    \"\"\"AJAX endpoint for ID number lookup and validation\"\"\"\n    id_number = request.GET.get('id_number', '').strip()\n    \n    if not id_number:\n        return JsonResponse({'valid': False, 'error': 'ID number required'})\n    \n    try:\n        from apps.policies.models_sa import validate_sa_id_number\n        validate_sa_id_number(id_number)\n        \n        # Check if customer already exists\n        existing = SAFuneralPolicyHolder.objects.filter(\n            sa_id_number=id_number\n        ).first()\n        \n        if existing:\n            return JsonResponse({\n                'valid': True,\n                'exists': True,\n                'customer_id': existing.id,\n                'name': existing.full_name,\n                'message': f'Customer {existing.full_name} already exists'\n            })\n        \n        # Extract info from ID\n        year = int(id_number[:2])\n        current_year = timezone.now().year % 100\n        if year <= current_year:\n            year += 2000\n        else:\n            year += 1900\n        \n        month = int(id_number[2:4])\n        day = int(id_number[4:6])\n        gender_digit = int(id_number[6:10])\n        gender = 'M' if gender_digit >= 5000 else 'F'\n        \n        birth_date = datetime(year, month, day).date()\n        age = (timezone.now().date() - birth_date).days // 365\n        \n        return JsonResponse({\n            'valid': True,\n            'exists': False,\n            'extracted_info': {\n                'date_of_birth': birth_date.isoformat(),\n                'gender': gender,\n                'age': age,\n            }\n        })\n        \n    except Exception as e:\n        return JsonResponse({\n            'valid': False,\n            'error': str(e)\n        })