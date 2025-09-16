from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from .models import ClaimType, Claim, ClaimStatusHistory, ClaimAssessment, ClaimPayment


@admin.register(ClaimType)
class ClaimTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'typical_processing_days', 'active', 'created_at')
    list_filter = ('active', 'typical_processing_days', 'created_at')
    search_fields = ('name', 'description')
    ordering = ('name',)


class ClaimStatusHistoryInline(admin.TabularInline):
    model = ClaimStatusHistory
    extra = 0
    readonly_fields = ('changed_at', 'changed_by')
    ordering = ('-changed_at',)


@admin.register(Claim)
class ClaimAdmin(admin.ModelAdmin):
    list_display = ('claim_number', 'policy_holder_name', 'claim_type', 'claimed_amount', 
                   'status', 'priority', 'assigned_adjuster', 'days_since_submitted', 'is_overdue')
    list_filter = ('status', 'priority', 'claim_type', 'submitted_date', 'assigned_adjuster')
    search_fields = ('claim_number', 'policy__policy_number', 'policy__policy_holder__user__first_name',
                    'policy__policy_holder__user__last_name', 'incident_location')
    readonly_fields = ('claim_number', 'days_since_submitted', 'days_until_target_resolution', 'is_overdue')
    ordering = ('-submitted_date',)
    
    inlines = [ClaimStatusHistoryInline]
    
    fieldsets = (
        ('Claim Information', {
            'fields': ('claim_number', 'policy', 'claim_type', 'status', 'priority')
        }),
        ('Incident Details', {
            'fields': ('incident_date', 'incident_location', 'incident_description')
        }),
        ('Financial Details', {
            'fields': ('claimed_amount', 'approved_amount')
        }),
        ('Processing', {
            'fields': ('assigned_adjuster', 'target_resolution_date', 'days_since_submitted', 
                      'days_until_target_resolution', 'is_overdue')
        }),
        ('Notes', {
            'fields': ('adjuster_notes', 'rejection_reason')
        }),
    )
    
    def policy_holder_name(self, obj):
        return obj.policy.policy_holder.full_name
    policy_holder_name.short_description = "Policy Holder"
    
    def is_overdue(self, obj):
        if obj.is_overdue:
            return format_html('<span style="color: red;">✗ Overdue</span>')
        return format_html('<span style="color: green;">✓ On Track</span>')
    is_overdue.short_description = "Status"
    is_overdue.boolean = True


@admin.register(ClaimAssessment)
class ClaimAssessmentAdmin(admin.ModelAdmin):
    list_display = ('claim_number', 'assessor', 'assessment_outcome', 'recommended_amount', 'assessment_date')
    list_filter = ('assessment_outcome', 'site_inspection_required', 'assessment_date')
    search_fields = ('claim__claim_number', 'assessor__username')
    
    def claim_number(self, obj):
        return obj.claim.claim_number
    claim_number.short_description = "Claim Number"


@admin.register(ClaimPayment)
class ClaimPaymentAdmin(admin.ModelAdmin):
    list_display = ('payment_reference', 'claim_number', 'amount', 'payment_method', 
                   'payment_status', 'beneficiary_name', 'payment_date')
    list_filter = ('payment_status', 'payment_method', 'payment_date')
    search_fields = ('payment_reference', 'claim__claim_number', 'beneficiary_name')
    readonly_fields = ('payment_reference',)
    
    def claim_number(self, obj):
        return obj.claim.claim_number
    claim_number.short_description = "Claim Number"