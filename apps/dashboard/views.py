"""
Simple Dashboard Views - "What do you want to do today?" Interface
"""

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
import json


def dashboard_home(request):
    """Main dashboard - What do you want to do today?"""
    
    # Demo data for now
    context = {
        'user': request.user if request.user.is_authenticated else None,
        'urgent_tasks': [],
        'today_stats': {
            'new_customers': 12,
            'new_policies': 8,
            'claims_pending': 3,
            'fica_reviews_due': 5,
        },
        'recent_customers': [],
    }
    
    return render(request, 'dashboard/home.html', context)


def quick_actions(request):
    """Quick actions page"""
    return JsonResponse({'status': 'ok'})


# Simple demo views for new customer workflow
class NewCustomerWizard:
    
    @staticmethod
    def start_wizard(request):
        """Choose your path for new customer"""
        return render(request, 'dashboard/demo_placeholder.html', {
            'title': 'New Customer - Choose Your Path',
            'step': '1 of 6'
        })
    
    @staticmethod 
    def quick_start(request):
        """Quick start customer form"""
        return render(request, 'dashboard/demo_placeholder.html', {
            'title': 'New Customer - Personal Information',
            'step': '1 of 6'
        })
    
    @staticmethod
    def coverage_selection(request):
        """Coverage selection step"""
        return render(request, 'dashboard/demo_placeholder.html', {
            'title': 'New Customer - Choose Coverage',
            'step': '2 of 6'
        })
    
    @staticmethod
    def health_questions(request):
        """Health questions step"""
        return render(request, 'dashboard/demo_placeholder.html', {
            'title': 'New Customer - Health Questions',
            'step': '3 of 6'
        })
    
    @staticmethod
    def beneficiaries(request):
        """Beneficiaries step"""
        return render(request, 'dashboard/demo_placeholder.html', {
            'title': 'New Customer - Beneficiaries',
            'step': '4 of 6'
        })
    
    @staticmethod
    def payment_setup(request):
        """Payment setup step"""
        return render(request, 'dashboard/demo_placeholder.html', {
            'title': 'New Customer - Payment Setup',
            'step': '5 of 6'
        })
    
    @staticmethod
    def application_review(request):
        """Application review step"""
        return render(request, 'dashboard/demo_placeholder.html', {
            'title': 'New Customer - Review Application',
            'step': '6 of 6'
        })


def customer_search(request):
    """Customer search page"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'Find Customer',
        'description': 'Search for existing customers by ID, name, mobile or policy number'
    })


def customer_profile(request, customer_id):
    """Customer profile page"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': f'Customer Profile - {customer_id}',
        'description': 'View and manage customer details, policies and claims'
    })


def customer_edit(request, customer_id):
    """Customer edit page"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': f'Edit Customer - {customer_id}'
    })


def customer_new_policy(request, customer_id):
    """Add new policy for customer"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': f'New Policy for Customer {customer_id}'
    })


def customer_fica_review(request, customer_id):
    """FICA review for customer"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': f'FICA Review for Customer {customer_id}'
    })


# Bulk Operations
def bulk_operations_dashboard(request):
    """Main bulk operations dashboard"""
    
    stats = {
        'total_customers': 1247,
        'total_policies': 2156,
        'active_policies': 1998,
        'pending_claims': 8,
    }
    
    recent_imports = [
        {
            'id': 1,
            'type': 'Customers',
            'filename': 'customers_batch_001.csv',
            'success_count': 25,
            'error_count': 0,
            'status': 'success',
            'created_at': '2024-01-15 14:30:00',
            'icon': 'users',
            'get_status_display': 'Completed',
            'error_file': None
        },
        {
            'id': 2,
            'type': 'Policies',
            'filename': 'policies_import.csv',
            'success_count': 12,
            'error_count': 3,
            'status': 'error',
            'created_at': '2024-01-14 09:15:00',
            'icon': 'file-text',
            'get_status_display': 'Completed with Errors',
            'error_file': '/media/errors/policies_errors.csv'
        }
    ]
    
    context = {
        'recent_imports': recent_imports,
        'stats': stats,
    }
    
    return render(request, 'dashboard/bulk_operations/dashboard.html', context)


def bulk_import_customers(request):
    """Bulk import customers from CSV"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'Bulk Import Customers',
        'description': 'Upload CSV file to import multiple customers at once'
    })


def bulk_import_policies(request):
    """Bulk import policies from CSV"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'Bulk Import Policies',
        'description': 'Upload CSV file to create multiple policies'
    })


def bulk_import_claims(request):
    """Bulk import claims from CSV"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'Bulk Import Claims',
        'description': 'Upload CSV file to process multiple claims'
    })


# Template download functions
def download_customer_template():
    """Download CSV template for customer import"""
    from django.http import HttpResponse
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="customer_template.csv"'
    response.write("first_name,last_name,sa_id_number,email,mobile\n")
    response.write("John,Smith,8501015009087,john@email.com,+27821234567\n")
    return response


def download_policy_template():
    """Download CSV template for policy import"""
    from django.http import HttpResponse
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="policy_template.csv"'
    response.write("customer_id,coverage_amount,beneficiary_name,beneficiary_id\n")
    response.write("1,25000,Mary Smith,8206127890123\n")
    return response


def download_claims_template():
    """Download CSV template for claims import"""
    from django.http import HttpResponse
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="claims_template.csv"'
    response.write("policy_number,date_of_death,claim_amount,claimant_name\n")
    response.write("FUN20240001,2024-02-15,25000,Mary Smith\n")
    return response


# Claims views
def claims_dashboard(request):
    """Claims dashboard"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'Claims Dashboard',
        'description': 'Process and manage death benefit claims'
    })


def new_claim(request):
    """Submit new claim"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'Submit New Claim',
        'description': 'Submit a new death benefit claim'
    })


def claim_detail(request, claim_id):
    """Claim detail page"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': f'Claim Details - {claim_id}'
    })


def claim_review(request, claim_id):
    """Review claim"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': f'Review Claim - {claim_id}'
    })


def claim_approve(request, claim_id):
    """Approve claim"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': f'Approve Claim - {claim_id}'
    })


def claim_decline(request, claim_id):
    """Decline claim"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': f'Decline Claim - {claim_id}'
    })


def claim_documents(request, claim_id):
    """Claim documents"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': f'Claim Documents - {claim_id}'
    })


def overdue_claims(request):
    """Overdue claims list"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'Overdue Claims',
        'description': 'Claims that require immediate attention'
    })


# Reports
def reports_dashboard(request):
    """Reports dashboard"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'Reports Dashboard',
        'description': 'View reports and analytics'
    })


def daily_report(request):
    """Daily report"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'Daily Report'
    })


def weekly_report(request):
    """Weekly report"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'Weekly Report'
    })


def monthly_report(request):
    """Monthly report"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'Monthly Report'
    })


def agent_performance(request):
    """Agent performance report"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'Agent Performance Report'
    })


def regulatory_reports(request):
    """Regulatory reports"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'Regulatory Reports'
    })


def my_performance(request):
    """My performance dashboard"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'My Performance Dashboard'
    })


# Export views
def bulk_export_customers(request):
    """Bulk export customers"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'Export Customers'
    })


def bulk_export_policies(request):
    """Bulk export policies"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'Export Policies'
    })


def bulk_export_claims(request):
    """Bulk export claims"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'Export Claims'
    })


# Quick tasks
def quick_search(request):
    """Quick search"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'Quick Search'
    })


def quick_quote(request):
    """Quick quote"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'Quick Quote'
    })


def outstanding_payments(request):
    """Outstanding payments"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'Outstanding Payments'
    })


def renewal_due(request):
    """Renewals due"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'Renewals Due'
    })


def grace_period_policies(request):
    """Grace period policies"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'Grace Period Policies'
    })


# Policy Management Views
def policy_detail(request, policy_id):
    """Policy detail page"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': f'Policy Details - {policy_id}'
    })


def policy_edit(request, policy_id):
    """Policy edit page"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': f'Edit Policy - {policy_id}'
    })


def policy_beneficiaries(request, policy_id):
    """Policy beneficiaries management"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': f'Policy Beneficiaries - {policy_id}'
    })


def policy_payments(request, policy_id):
    """Policy payments history"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': f'Policy Payments - {policy_id}'
    })


def policy_documents(request, policy_id):
    """Policy documents"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': f'Policy Documents - {policy_id}'
    })


def policy_cancel(request, policy_id):
    """Cancel policy"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': f'Cancel Policy - {policy_id}'
    })


# AJAX endpoints
def ajax_id_lookup(request):
    """Look up customer by ID number"""
    id_number = request.GET.get('id_number', '')
    
    # Demo response
    return JsonResponse({
        'found': True,
        'customer': {
            'name': 'John Smith',
            'age': 39,
            'gender': 'Male',
            'birth_date': '1985-01-01',
        }
    })


def ajax_customer_search(request):
    """Search customers"""
    query = request.GET.get('q', '')
    
    # Demo response
    return JsonResponse({
        'customers': [
            {'id': 1, 'name': 'John Smith', 'id_number': '8501015009087'},
            {'id': 2, 'name': 'Mary Johnson', 'id_number': '7506123456789'},
        ]
    })


def ajax_premium_calculation(request):
    """Calculate premium"""
    coverage = request.GET.get('coverage', '0')
    age = request.GET.get('age', '0')
    
    # Demo calculation
    monthly_premium = float(coverage) / 1000 * 4.50
    
    return JsonResponse({
        'monthly_premium': monthly_premium,
        'annual_premium': monthly_premium * 12,
    })


def ajax_bank_lookup(request):
    """Look up bank details"""
    branch_code = request.GET.get('branch_code', '')
    
    # Demo response
    return JsonResponse({
        'bank_name': 'First National Bank',
        'branch_name': 'Rosebank',
        'valid': True,
    })


def ajax_beneficiary_lookup(request):
    """Look up beneficiary by ID"""
    id_number = request.GET.get('id_number', '')
    
    # Demo response
    return JsonResponse({
        'found': True,
        'beneficiary': {
            'name': 'Mary Smith',
            'age': 37,
            'relationship_suggestion': 'spouse',
        }
    })


# Mobile API
def mobile_dashboard(request):
    """Mobile dashboard API"""
    return JsonResponse({
        'urgent_tasks': 2,
        'today_stats': {
            'new_customers': 12,
            'claims_pending': 3,
        }
    })


def mobile_quick_quote(request):
    """Mobile quick quote API"""
    return JsonResponse({
        'coverage_options': [10000, 25000, 50000, 75000, 100000],
        'age_brackets': ['18-30', '31-45', '46-60', '61-75']
    })


def mobile_customer_search(request):
    """Mobile customer search API"""
    return JsonResponse({
        'recent_customers': [
            {'name': 'John Smith', 'id_last_4': '5009'},
            {'name': 'Mary Johnson', 'id_last_4': '6789'},
        ]
    })


# Workflow management
def save_workflow_draft(request):
    """Save workflow draft"""
    data = json.loads(request.body)
    request.session['workflow_draft'] = data
    return JsonResponse({'status': 'saved'})


def load_workflow_draft(request):
    """Load workflow draft"""
    draft = request.session.get('workflow_draft', {})
    return JsonResponse(draft)


def clear_workflow_draft(request):
    """Clear workflow draft"""
    request.session.pop('workflow_draft', None)
    return JsonResponse({'status': 'cleared'})


# Notifications
def notifications_list(request):
    """Notifications list"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'Notifications'
    })


def mark_notification_read(request, notification_id):
    """Mark notification as read"""
    return JsonResponse({'status': 'marked_read'})


def mark_all_notifications_read(request):
    """Mark all notifications as read"""
    return JsonResponse({'status': 'all_marked_read'})


# Specialized workflows
def onboard_individual(request):
    """Individual customer onboarding"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'Individual Customer Onboarding'
    })


def onboard_family(request):
    """Family onboarding"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'Family Onboarding'
    })


def onboard_group(request):
    """Group onboarding"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'Group Onboarding'
    })


def policy_upgrade_workflow(request):
    """Policy upgrade workflow"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'Policy Upgrade Workflow'
    })


def claim_settlement_workflow(request):
    """Claim settlement workflow"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'Claim Settlement Workflow'
    })


def fica_renewal_workflow(request):
    """FICA renewal workflow"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'FICA Renewal Workflow'
    })


def premium_holiday_workflow(request):
    """Premium holiday workflow"""
    return render(request, 'dashboard/demo_placeholder.html', {
        'title': 'Premium Holiday Workflow'
    })