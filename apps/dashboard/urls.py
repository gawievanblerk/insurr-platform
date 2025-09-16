"""
URL Configuration for Dashboard App
Simple workflow-based URLs following "what do you want to do today" approach
"""

from django.urls import path, include
from . import views
from . import bulk_operations

app_name = 'dashboard'

urlpatterns = [
    # Main Dashboard
    path('', views.dashboard_home, name='home'),
    path('quick-actions/', views.quick_actions, name='quick_actions'),
    
    # New Customer Workflow
    path('new-customer/', include([
        path('start/', views.NewCustomerWizard.start_wizard, name='new_customer_start'),
        path('quick-start/', views.NewCustomerWizard.quick_start, name='quick_start'),
        path('coverage/', views.NewCustomerWizard.coverage_selection, name='coverage_selection'),
        path('health/', views.NewCustomerWizard.health_questions, name='health_questions'),
        path('beneficiaries/', views.NewCustomerWizard.beneficiaries, name='beneficiaries'),
        path('payment/', views.NewCustomerWizard.payment_setup, name='payment_setup'),
        path('review/', views.NewCustomerWizard.application_review, name='application_review'),
    ])),
    
    # Customer Management
    path('customers/', include([
        path('search/', views.customer_search, name='customer_search'),
        path('<int:customer_id>/', views.customer_profile, name='customer_profile'),
        path('<int:customer_id>/edit/', views.customer_edit, name='customer_edit'),
        path('<int:customer_id>/new-policy/', views.customer_new_policy, name='customer_new_policy'),
        path('<int:customer_id>/fica-review/', views.customer_fica_review, name='customer_fica_review'),
    ])),
    
    # Policy Management
    path('policies/', include([
        path('<int:policy_id>/', views.policy_detail, name='policy_detail'),
        path('<int:policy_id>/edit/', views.policy_edit, name='policy_edit'),
        path('<int:policy_id>/beneficiaries/', views.policy_beneficiaries, name='policy_beneficiaries'),
        path('<int:policy_id>/payments/', views.policy_payments, name='policy_payments'),
        path('<int:policy_id>/documents/', views.policy_documents, name='policy_documents'),
        path('<int:policy_id>/cancel/', views.policy_cancel, name='policy_cancel'),
    ])),
    
    # Claims Management
    path('claims/', include([
        path('', views.claims_dashboard, name='claims_dashboard'),
        path('new/', views.new_claim, name='new_claim'),
        path('<int:claim_id>/', views.claim_detail, name='claim_detail'),
        path('<int:claim_id>/review/', views.claim_review, name='claim_review'),
        path('<int:claim_id>/approve/', views.claim_approve, name='claim_approve'),
        path('<int:claim_id>/decline/', views.claim_decline, name='claim_decline'),
        path('<int:claim_id>/documents/', views.claim_documents, name='claim_documents'),
        path('overdue/', views.overdue_claims, name='overdue_claims'),
    ])),
    
    # Reports and Analytics
    path('reports/', include([
        path('', views.reports_dashboard, name='reports'),
        path('daily/', views.daily_report, name='daily_report'),
        path('weekly/', views.weekly_report, name='weekly_report'),
        path('monthly/', views.monthly_report, name='monthly_report'),
        path('agent-performance/', views.agent_performance, name='agent_performance'),
        path('regulatory/', views.regulatory_reports, name='regulatory_reports'),
        path('my-performance/', views.my_performance, name='my_performance'),
    ])),
    
    # Bulk Operations
    path('bulk/', include([
        path('', views.bulk_operations_dashboard, name='bulk_operations'),
        
        # Import Operations
        path('import/', include([
            path('customers/', views.bulk_import_customers, name='bulk_import_customers'),
            path('policies/', views.bulk_import_policies, name='bulk_import_policies'),
            path('claims/', views.bulk_import_claims, name='bulk_import_claims'),
        ])),
        
        # Export Operations
        path('export/', include([
            path('customers/', views.bulk_export_customers, name='bulk_export_customers'),
            path('policies/', views.bulk_export_policies, name='bulk_export_policies'),
            path('claims/', views.bulk_export_claims, name='bulk_export_claims'),
        ])),
        
        # Template Downloads
        path('templates/', include([
            path('customers.csv', views.download_customer_template, name='customer_template'),
            path('policies.csv', views.download_policy_template, name='policy_template'),
            path('claims.csv', views.download_claims_template, name='claims_template'),
        ])),
    ])),
    
    # Quick Tasks
    path('quick/', include([
        path('search/', views.quick_search, name='quick_search'),
        path('quote/', views.quick_quote, name='quick_quote'),
        path('outstanding-payments/', views.outstanding_payments, name='outstanding_payments'),
        path('renewal-due/', views.renewal_due, name='renewal_due'),
        path('grace-period-policies/', views.grace_period_policies, name='grace_period_policies'),
    ])),
    
    # AJAX Endpoints
    path('ajax/', include([
        path('id-lookup/', views.ajax_id_lookup, name='ajax_id_lookup'),
        path('customer-search/', views.ajax_customer_search, name='ajax_customer_search'),
        path('premium-calculation/', views.ajax_premium_calculation, name='ajax_premium_calculation'),
        path('bank-lookup/', views.ajax_bank_lookup, name='ajax_bank_lookup'),
        path('beneficiary-lookup/', views.ajax_beneficiary_lookup, name='ajax_beneficiary_lookup'),
    ])),
    
    # Mobile API (if needed)
    path('api/mobile/', include([
        path('dashboard/', views.mobile_dashboard, name='mobile_dashboard'),
        path('quick-quote/', views.mobile_quick_quote, name='mobile_quick_quote'),
        path('customer-search/', views.mobile_customer_search, name='mobile_customer_search'),
    ])),
    
    # Workflow Status
    path('workflow/', include([
        path('save-draft/', views.save_workflow_draft, name='save_workflow_draft'),
        path('load-draft/', views.load_workflow_draft, name='load_workflow_draft'),
        path('clear-draft/', views.clear_workflow_draft, name='clear_workflow_draft'),
    ])),
    
    # Notifications
    path('notifications/', include([
        path('', views.notifications_list, name='notifications'),
        path('<int:notification_id>/mark-read/', views.mark_notification_read, name='mark_notification_read'),
        path('mark-all-read/', views.mark_all_notifications_read, name='mark_all_notifications_read'),
    ])),
]

# Additional patterns for specific use cases
workflow_patterns = [
    # Customer onboarding flows
    path('onboard/', include([
        path('individual/', views.onboard_individual, name='onboard_individual'),
        path('family/', views.onboard_family, name='onboard_family'),
        path('group/', views.onboard_group, name='onboard_group'),
    ])),
    
    # Specialized workflows
    path('workflows/', include([
        path('policy-upgrade/', views.policy_upgrade_workflow, name='policy_upgrade'),
        path('claim-settlement/', views.claim_settlement_workflow, name='claim_settlement'),
        path('fica-renewal/', views.fica_renewal_workflow, name='fica_renewal'),
        path('premium-holiday/', views.premium_holiday_workflow, name='premium_holiday'),
    ])),
]

# Add workflow patterns to main urlpatterns
urlpatterns.extend(workflow_patterns)