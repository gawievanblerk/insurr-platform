from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from django.utils.safestring import mark_safe
from .models import PolicyType, PolicyHolder, Policy, PolicyBeneficiary


@admin.register(PolicyType)
class PolicyTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'base_premium_rate', 'minimum_coverage', 'maximum_coverage', 'active')
    list_filter = ('category', 'active', 'created_at')
    search_fields = ('name', 'description')
    ordering = ('category', 'name')


class PolicyBeneficiaryInline(admin.TabularInline):
    model = PolicyBeneficiary
    extra = 1
    fields = ('first_name', 'last_name', 'relationship', 'percentage', 'phone_number', 'email')


@admin.register(PolicyHolder)
class PolicyHolderAdmin(admin.ModelAdmin):
    list_display = ('policy_number', 'full_name', 'id_number', 'age', 'phone_number', 'city', 'created_at')
    list_filter = ('gender', 'marital_status', 'province', 'created_at')
    search_fields = ('policy_number', 'user__first_name', 'user__last_name', 'id_number', 'phone_number')
    readonly_fields = ('policy_number', 'age')
    ordering = ('-created_at',)
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('user', 'policy_number', 'id_number', 'date_of_birth', 'gender', 'marital_status')
        }),
        ('Contact Information', {
            'fields': ('phone_number', 'address_line1', 'address_line2', 'city', 'province', 'postal_code', 'country')
        }),
        ('Professional Information', {
            'fields': ('occupation', 'annual_income')
        }),
    )
    
    def age(self, obj):
        return f"{obj.age} years" if obj.age else "N/A"
    age.short_description = "Age"


@admin.register(Policy)
class PolicyAdmin(admin.ModelAdmin):
    list_display = ('policy_number', 'policy_holder_name', 'policy_type', 'coverage_amount', 
                   'premium_amount', 'payment_frequency', 'status', 'is_active_display', 'days_until_expiry')
    list_filter = ('status', 'policy_type', 'payment_frequency', 'start_date', 'end_date', 'created_at')
    search_fields = ('policy_number', 'policy_holder__user__first_name', 
                    'policy_holder__user__last_name', 'policy_holder__policy_number')
    readonly_fields = ('policy_number', 'premium_amount', 'annual_premium', 'is_active_display', 'days_until_expiry')
    ordering = ('-created_at',)
    
    inlines = [PolicyBeneficiaryInline]
    
    fieldsets = (
        ('Policy Information', {
            'fields': ('policy_number', 'policy_holder', 'policy_type', 'status')
        }),
        ('Coverage Details', {
            'fields': ('coverage_amount', 'premium_amount', 'annual_premium', 'deductible', 'payment_frequency')
        }),
        ('Policy Dates', {
            'fields': ('start_date', 'end_date', 'next_premium_due', 'is_active_display', 'days_until_expiry')
        }),
        ('Administrative', {
            'fields': ('created_by', 'underwriter_notes')
        }),
    )
    
    def policy_holder_name(self, obj):
        return obj.policy_holder.full_name
    policy_holder_name.short_description = "Policy Holder"
    
    def is_active_display(self, obj):
        return obj.is_active
    is_active_display.short_description = "Active"
    is_active_display.boolean = True
    
    def days_until_expiry(self, obj):
        days = obj.days_until_expiry
        if days < 0:
            return format_html('<span style="color: red;">Expired</span>')
        elif days <= 30:
            return format_html('<span style="color: orange;">{} days</span>', days)
        else:
            return format_html('<span style="color: green;">{} days</span>', days)
    days_until_expiry.short_description = "Days Until Expiry"


@admin.register(PolicyBeneficiary)
class PolicyBeneficiaryAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'policy_policy_number', 'relationship', 'percentage', 'benefit_amount')
    list_filter = ('relationship', 'policy__policy_type')
    search_fields = ('first_name', 'last_name', 'id_number', 'policy__policy_number')
    
    def policy_policy_number(self, obj):
        return obj.policy.policy_number
    policy_policy_number.short_description = "Policy Number"
    
    def benefit_amount(self, obj):
        return f"R{obj.benefit_amount:,.2f}"
    benefit_amount.short_description = "Benefit Amount"