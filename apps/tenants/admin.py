from django.contrib import admin
from django.contrib.auth.models import User
from django.utils.html import format_html
from django.urls import reverse
from django.contrib import messages
from .models import (
    Tenant, TenantUser, TenantDomain, TenantSettings,
    Carrier, Intermediary, CarrierUser, IntermediaryRepresentative
)


class TenantUserInline(admin.TabularInline):
    """Inline admin for tenant users"""
    model = TenantUser
    extra = 0
    autocomplete_fields = ['user']
    readonly_fields = ['joined_at']


class TenantDomainInline(admin.TabularInline):
    """Inline admin for tenant domains"""
    model = TenantDomain
    extra = 0
    readonly_fields = ['created_at']


class TenantSettingsInline(admin.StackedInline):
    """Inline admin for tenant settings"""
    model = TenantSettings
    extra = 0
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Tenant)
class TenantAdmin(admin.ModelAdmin):
    """Admin interface for Tenant model"""
    
    list_display = [
        'name', 
        'subdomain', 
        'schema_name',
        'user_count',
        'is_active', 
        'created_at',
        'admin_actions'
    ]
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'subdomain', 'schema_name', 'description']
    readonly_fields = ['schema_name', 'created_at', 'updated_at', 'user_count']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'subdomain', 'description', 'is_active')
        }),
        ('Schema Information', {
            'fields': ('schema_name',),
            'classes': ('collapse',)
        }),
        ('Limits', {
            'fields': ('max_users', 'max_policies')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    inlines = [TenantUserInline, TenantDomainInline, TenantSettingsInline]
    
    actions = ['activate_tenants', 'deactivate_tenants', 'create_schema_for_tenants']
    
    def user_count(self, obj):
        """Display user count for tenant"""
        count = obj.get_user_count()
        return f"{count}/{obj.max_users}"
    user_count.short_description = "Users"
    
    def admin_actions(self, obj):
        """Display admin action buttons"""
        return format_html(
            '<a class="button" href="{}">Manage Users</a> '
            '<a class="button" href="{}">Settings</a>',
            reverse('admin:tenants_tenantuser_changelist') + f'?tenant__id__exact={obj.id}',
            reverse('admin:tenants_tenantsettings_change', args=[obj.settings.id]) if hasattr(obj, 'settings') else '#'
        )
    admin_actions.short_description = "Actions"
    admin_actions.allow_tags = True
    
    def activate_tenants(self, request, queryset):
        """Activate selected tenants"""
        updated = queryset.update(is_active=True)
        self.message_user(
            request,
            f'{updated} tenants were successfully activated.',
            messages.SUCCESS
        )
    activate_tenants.short_description = "Activate selected tenants"
    
    def deactivate_tenants(self, request, queryset):
        """Deactivate selected tenants"""
        updated = queryset.update(is_active=False)
        self.message_user(
            request,
            f'{updated} tenants were successfully deactivated.',
            messages.SUCCESS
        )
    deactivate_tenants.short_description = "Deactivate selected tenants"
    
    def create_schema_for_tenants(self, request, queryset):
        """Create database schemas for selected tenants"""
        created = 0
        for tenant in queryset:
            try:
                tenant.create_schema()
                created += 1
            except Exception as e:
                self.message_user(
                    request,
                    f'Error creating schema for {tenant.name}: {str(e)}',
                    messages.ERROR
                )
        
        if created > 0:
            self.message_user(
                request,
                f'Schemas created for {created} tenants.',
                messages.SUCCESS
            )
    create_schema_for_tenants.short_description = "Create schemas for selected tenants"
    
    def save_model(self, request, obj, form, change):
        """Override save to handle schema creation"""
        is_new = not change
        super().save_model(request, obj, form, change)
        
        if is_new:
            try:
                # Create tenant settings if they don't exist
                if not hasattr(obj, 'settings'):
                    TenantSettings.objects.create(tenant=obj)
                
                self.message_user(
                    request,
                    f'Tenant {obj.name} created successfully.',
                    messages.SUCCESS
                )
            except Exception as e:
                self.message_user(
                    request,
                    f'Error setting up tenant: {str(e)}',
                    messages.ERROR
                )


@admin.register(TenantUser)
class TenantUserAdmin(admin.ModelAdmin):
    """Admin interface for TenantUser model"""
    
    list_display = [
        'user',
        'tenant', 
        'role',
        'is_active',
        'joined_at'
    ]
    list_filter = ['role', 'is_active', 'tenant', 'joined_at']
    search_fields = [
        'user__username', 
        'user__email', 
        'user__first_name', 
        'user__last_name',
        'tenant__name'
    ]
    autocomplete_fields = ['user', 'tenant']
    readonly_fields = ['joined_at']
    
    fieldsets = (
        ('Association', {
            'fields': ('tenant', 'user')
        }),
        ('Role & Status', {
            'fields': ('role', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('joined_at',),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['promote_to_admin', 'demote_to_user', 'activate_users', 'deactivate_users']
    
    def promote_to_admin(self, request, queryset):
        """Promote selected users to admin role"""
        updated = queryset.update(role=TenantUser.ADMIN)
        self.message_user(
            request,
            f'{updated} users were promoted to admin.',
            messages.SUCCESS
        )
    promote_to_admin.short_description = "Promote to admin"
    
    def demote_to_user(self, request, queryset):
        """Demote selected users to regular user role"""
        updated = queryset.update(role=TenantUser.USER)
        self.message_user(
            request,
            f'{updated} users were demoted to regular user.',
            messages.SUCCESS
        )
    demote_to_user.short_description = "Demote to user"
    
    def activate_users(self, request, queryset):
        """Activate selected tenant users"""
        updated = queryset.update(is_active=True)
        self.message_user(
            request,
            f'{updated} tenant users were activated.',
            messages.SUCCESS
        )
    activate_users.short_description = "Activate users"
    
    def deactivate_users(self, request, queryset):
        """Deactivate selected tenant users"""
        updated = queryset.update(is_active=False)
        self.message_user(
            request,
            f'{updated} tenant users were deactivated.',
            messages.SUCCESS
        )
    deactivate_users.short_description = "Deactivate users"


@admin.register(TenantDomain)
class TenantDomainAdmin(admin.ModelAdmin):
    """Admin interface for TenantDomain model"""
    
    list_display = [
        'domain',
        'tenant',
        'is_primary',
        'is_active',
        'created_at'
    ]
    list_filter = ['is_primary', 'is_active', 'created_at']
    search_fields = ['domain', 'tenant__name']
    autocomplete_fields = ['tenant']
    readonly_fields = ['created_at']
    
    fieldsets = (
        ('Domain Information', {
            'fields': ('tenant', 'domain')
        }),
        ('Settings', {
            'fields': ('is_primary', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )


@admin.register(TenantSettings)
class TenantSettingsAdmin(admin.ModelAdmin):
    """Admin interface for TenantSettings model"""
    
    list_display = [
        'tenant',
        'admin_email',
        'feature_summary',
        'updated_at'
    ]
    list_filter = [
        'enable_policies',
        'enable_claims', 
        'enable_payments',
        'require_fica_compliance',
        'require_popi_compliance'
    ]
    search_fields = ['tenant__name', 'admin_email']
    autocomplete_fields = ['tenant']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Tenant', {
            'fields': ('tenant',)
        }),
        ('Branding', {
            'fields': ('logo', 'primary_color', 'secondary_color')
        }),
        ('Features', {
            'fields': (
                'enable_policies',
                'enable_claims',
                'enable_payments', 
                'enable_reports',
                'enable_api'
            )
        }),
        ('Compliance', {
            'fields': (
                'require_fica_compliance',
                'require_popi_compliance'
            )
        }),
        ('Notifications', {
            'fields': ('admin_email',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def feature_summary(self, obj):
        """Display enabled features summary"""
        features = []
        if obj.enable_policies:
            features.append("Policies")
        if obj.enable_claims:
            features.append("Claims")
        if obj.enable_payments:
            features.append("Payments")
        if obj.enable_reports:
            features.append("Reports")
        if obj.enable_api:
            features.append("API")
        
        return ", ".join(features) if features else "None"
    feature_summary.short_description = "Enabled Features"


# Customize User admin to show tenant memberships
class TenantUserInlineForUser(admin.TabularInline):
    """Inline to show tenant memberships in User admin"""
    model = TenantUser
    extra = 0
    readonly_fields = ['joined_at']
    autocomplete_fields = ['tenant']


# Extend the existing User admin
admin.site.unregister(User)

@admin.register(User)
class CustomUserAdmin(admin.ModelAdmin):
    """Extended User admin with tenant information"""
    
    list_display = [
        'username',
        'email', 
        'first_name',
        'last_name',
        'is_staff',
        'is_active',
        'tenant_count'
    ]
    list_filter = [
        'is_staff', 
        'is_superuser',
        'is_active',
        'date_joined',
        'tenant_memberships__tenant'
    ]
    search_fields = [
        'username',
        'first_name', 
        'last_name',
        'email'
    ]
    
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'email')}),
        ('Permissions', {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions'),
        }),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )
    
    inlines = [TenantUserInlineForUser]
    
    def tenant_count(self, obj):
        """Display number of tenants user belongs to"""
        return obj.tenant_memberships.filter(is_active=True).count()
    tenant_count.short_description = "Tenants"


# ACORD Industry Structure Admin

class IntermediaryInline(admin.StackedInline):
    """Inline admin for intermediary within carrier"""
    model = Intermediary
    extra = 0
    readonly_fields = ['created_at', 'updated_at']
    fields = (
        'tenant', 'intermediary_type', 'legal_name', 'trading_name',
        'fsp_number', 'key_individual', 'commission_rate',
        'compliance_status', 'is_active'
    )


class CarrierUserInline(admin.TabularInline):
    """Inline admin for carrier users"""
    model = CarrierUser
    extra = 0
    autocomplete_fields = ['user']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Carrier)
class CarrierAdmin(admin.ModelAdmin):
    """Admin interface for Carrier model"""
    
    list_display = [
        'name',
        'naic_code',
        'fsca_license_number',
        'am_best_rating',
        'intermediary_count',
        'is_active',
        'created_at'
    ]
    list_filter = ['is_active', 'license_category', 'province', 'created_at']
    search_fields = [
        'name', 'legal_name', 'naic_code', 'fsca_license_number',
        'city', 'province'
    ]
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'legal_name', 'naic_code', 'am_best_rating')
        }),
        ('Contact Information', {
            'fields': (
                'address_line1', 'address_line2', 'city', 'province',
                'postal_code', 'country', 'phone', 'email', 'website'
            )
        }),
        ('Regulatory Information', {
            'fields': ('fsca_license_number', 'license_category')
        }),
        ('Business Details', {
            'fields': ('products_offered', 'territories_covered')
        }),
        ('Financial Information', {
            'fields': ('authorized_capital', 'solvency_ratio')
        }),
        ('System Settings', {
            'fields': ('is_active', 'enable_cross_tenant_access')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    inlines = [CarrierUserInline, IntermediaryInline]
    
    def intermediary_count(self, obj):
        """Display number of intermediaries for this carrier"""
        return obj.intermediaries.filter(is_active=True).count()
    intermediary_count.short_description = "Active Intermediaries"


@admin.register(Intermediary)
class IntermediaryAdmin(admin.ModelAdmin):
    """Admin interface for Intermediary model"""
    
    list_display = [
        'legal_name',
        'intermediary_type',
        'carrier',
        'tenant',
        'fsp_number',
        'compliance_status',
        'commission_rate',
        'is_active'
    ]
    list_filter = [
        'intermediary_type',
        'compliance_status',
        'is_active',
        'carrier',
        'province'
    ]
    search_fields = [
        'legal_name', 'trading_name', 'fsp_number',
        'key_individual', 'city', 'province'
    ]
    autocomplete_fields = ['tenant', 'carrier']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': (
                'tenant', 'carrier', 'intermediary_type',
                'legal_name', 'trading_name'
            )
        }),
        ('Regulatory Information', {
            'fields': ('fsp_number', 'key_individual')
        }),
        ('Contact Information', {
            'fields': (
                'address_line1', 'address_line2', 'city', 'province',
                'postal_code', 'phone', 'email', 'website'
            )
        }),
        ('Business Arrangements', {
            'fields': (
                'commission_rate', 'override_commission_rate',
                'territories_authorized', 'products_authorized'
            )
        }),
        ('Compliance', {
            'fields': (
                'compliance_status', 'last_audit_date', 'next_audit_date'
            )
        }),
        ('Financial', {
            'fields': ('credit_limit', 'outstanding_balance')
        }),
        ('Settings', {
            'fields': (
                'is_active', 'can_bind_coverage', 'requires_carrier_approval'
            )
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['mark_compliant', 'mark_non_compliant', 'suspend_intermediary']
    
    def mark_compliant(self, request, queryset):
        """Mark selected intermediaries as compliant"""
        updated = queryset.update(compliance_status='compliant')
        self.message_user(
            request,
            f'{updated} intermediaries marked as compliant.',
            messages.SUCCESS
        )
    mark_compliant.short_description = "Mark as compliant"
    
    def mark_non_compliant(self, request, queryset):
        """Mark selected intermediaries as non-compliant"""
        updated = queryset.update(compliance_status='non_compliant')
        self.message_user(
            request,
            f'{updated} intermediaries marked as non-compliant.',
            messages.WARNING
        )
    mark_non_compliant.short_description = "Mark as non-compliant"
    
    def suspend_intermediary(self, request, queryset):
        """Suspend selected intermediaries"""
        updated = queryset.update(compliance_status='suspended', is_active=False)
        self.message_user(
            request,
            f'{updated} intermediaries suspended.',
            messages.ERROR
        )
    suspend_intermediary.short_description = "Suspend intermediary"


@admin.register(CarrierUser)
class CarrierUserAdmin(admin.ModelAdmin):
    """Admin interface for CarrierUser model"""
    
    list_display = [
        'user',
        'carrier',
        'role',
        'employee_id',
        'department',
        'permissions_summary',
        'is_active'
    ]
    list_filter = [
        'role',
        'department',
        'is_active',
        'carrier',
        'hired_date'
    ]
    search_fields = [
        'user__username', 'user__email', 'user__first_name', 'user__last_name',
        'employee_id', 'department'
    ]
    autocomplete_fields = ['user', 'carrier']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('User Information', {
            'fields': ('user', 'carrier', 'role', 'employee_id', 'department')
        }),
        ('Permissions', {
            'fields': (
                'can_set_premiums', 'can_approve_policies', 'can_handle_claims',
                'can_manage_intermediaries', 'can_view_financials', 'can_access_all_tenants'
            )
        }),
        ('Territory Restrictions', {
            'fields': ('territory_restrictions',),
            'classes': ('collapse',)
        }),
        ('Employment Details', {
            'fields': ('hired_date', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def permissions_summary(self, obj):
        """Display summary of permissions"""
        perms = []
        if obj.can_set_premiums:
            perms.append("Premiums")
        if obj.can_approve_policies:
            perms.append("Policies")
        if obj.can_handle_claims:
            perms.append("Claims")
        if obj.can_manage_intermediaries:
            perms.append("Intermediaries")
        if obj.can_view_financials:
            perms.append("Financials")
        
        return ", ".join(perms) if perms else "Basic Access"
    permissions_summary.short_description = "Permissions"
    
    actions = ['grant_full_permissions', 'revoke_all_permissions']
    
    def grant_full_permissions(self, request, queryset):
        """Grant full permissions to selected carrier users"""
        updated = queryset.update(
            can_set_premiums=True,
            can_approve_policies=True,
            can_handle_claims=True,
            can_manage_intermediaries=True,
            can_view_financials=True,
            can_access_all_tenants=True
        )
        self.message_user(
            request,
            f'Full permissions granted to {updated} carrier users.',
            messages.SUCCESS
        )
    grant_full_permissions.short_description = "Grant full permissions"
    
    def revoke_all_permissions(self, request, queryset):
        """Revoke all permissions from selected carrier users"""
        updated = queryset.update(
            can_set_premiums=False,
            can_approve_policies=False,
            can_handle_claims=False,
            can_manage_intermediaries=False,
            can_view_financials=False,
            can_access_all_tenants=False
        )
        self.message_user(
            request,
            f'All permissions revoked from {updated} carrier users.',
            messages.WARNING
        )
    revoke_all_permissions.short_description = "Revoke all permissions"


@admin.register(IntermediaryRepresentative)
class IntermediaryRepresentativeAdmin(admin.ModelAdmin):
    """Admin interface for IntermediaryRepresentative model"""
    
    list_display = [
        'user',
        'intermediary',
        'role',
        'fais_fit_and_proper',
        'client_count_display',
        'compliance_summary',
        'is_active'
    ]
    list_filter = [
        'role',
        'fais_fit_and_proper',
        'is_active',
        'intermediary__intermediary_type',
        'intermediary__carrier'
    ]
    search_fields = [
        'user__username', 'user__email', 'user__first_name', 'user__last_name',
        'intermediary__legal_name'
    ]
    autocomplete_fields = ['user', 'intermediary']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('user', 'intermediary', 'role')
        }),
        ('Regulatory Information', {
            'fields': (
                'fais_fit_and_proper', 'regulatory_exam_date', 'cpe_credits'
            )
        }),
        ('Business Information', {
            'fields': (
                'client_limit', 'territory_assigned', 'sales_target', 'commission_rate'
            )
        }),
        ('Permissions', {
            'fields': (
                'can_create_policies', 'can_modify_policies', 'can_view_commissions',
                'can_manage_clients', 'can_submit_claims'
            )
        }),
        ('Employment Details', {
            'fields': ('start_date', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def client_count_display(self, obj):
        """Display client count vs limit"""
        count = obj.get_client_count()
        return f"{count}/{obj.client_limit}"
    client_count_display.short_description = "Clients"
    
    def compliance_summary(self, obj):
        """Display compliance summary"""
        status = []
        if obj.fais_fit_and_proper:
            status.append("FAIS✓")
        if obj.cpe_credits >= 30:  # Assuming 30 credits required
            status.append("CPE✓")
        else:
            status.append(f"CPE:{obj.cpe_credits}")
        
        return " | ".join(status)
    compliance_summary.short_description = "Compliance"
    
    actions = ['mark_fais_compliant', 'reset_cpe_credits']
    
    def mark_fais_compliant(self, request, queryset):
        """Mark selected representatives as FAIS compliant"""
        updated = queryset.update(fais_fit_and_proper=True)
        self.message_user(
            request,
            f'{updated} representatives marked as FAIS compliant.',
            messages.SUCCESS
        )
    mark_fais_compliant.short_description = "Mark FAIS compliant"
    
    def reset_cpe_credits(self, request, queryset):
        """Reset CPE credits to 0"""
        updated = queryset.update(cpe_credits=0)
        self.message_user(
            request,
            f'CPE credits reset for {updated} representatives.',
            messages.INFO
        )
    reset_cpe_credits.short_description = "Reset CPE credits"
