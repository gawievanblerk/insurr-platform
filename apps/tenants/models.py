from django.db import models, connection
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.utils.text import slugify
import re


class TenantManager(models.Manager):
    """Custom manager for Tenant model"""
    
    def create_tenant(self, name, subdomain, admin_user=None, description=None):
        """Create a new tenant with its own schema"""
        tenant = self.create(
            name=name,
            subdomain=subdomain,
            description=description or f"Tenant for {name}",
            is_active=True
        )
        
        # Create the schema
        tenant.create_schema()
        
        # Assign admin user if provided
        if admin_user:
            tenant.assign_admin(admin_user)
            
        return tenant


class Tenant(models.Model):
    """
    Tenant model for multi-tenant architecture.
    Each tenant gets its own database schema.
    """
    name = models.CharField(
        max_length=100,
        unique=True,
        help_text="Tenant organization name"
    )
    subdomain = models.CharField(
        max_length=63,
        unique=True,
        help_text="Subdomain for tenant access (e.g., 'tenant1' for tenant1.insurr.com)"
    )
    schema_name = models.CharField(
        max_length=63,
        unique=True,
        help_text="Database schema name"
    )
    description = models.TextField(
        blank=True,
        help_text="Description of the tenant organization"
    )
    is_active = models.BooleanField(
        default=True,
        help_text="Whether this tenant is active"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Tenant settings
    max_users = models.PositiveIntegerField(
        default=100,
        help_text="Maximum number of users allowed for this tenant"
    )
    max_policies = models.PositiveIntegerField(
        default=10000,
        help_text="Maximum number of policies allowed for this tenant"
    )
    
    objects = TenantManager()
    
    class Meta:
        db_table = 'tenants_tenant'
        ordering = ['name']
        
    def __str__(self):
        return f"{self.name} ({self.subdomain})"
    
    def clean(self):
        """Validate tenant data"""
        super().clean()
        
        # Validate subdomain format
        if not re.match(r'^[a-z0-9][a-z0-9-]*[a-z0-9]$', self.subdomain):
            raise ValidationError({
                'subdomain': 'Subdomain must contain only lowercase letters, numbers, and hyphens'
            })
            
        # Ensure schema name is valid
        if not self.schema_name:
            self.schema_name = f"tenant_{slugify(self.subdomain).replace('-', '_')}"
            
        # Validate schema name format
        if not re.match(r'^[a-z][a-z0-9_]*$', self.schema_name):
            raise ValidationError({
                'schema_name': 'Schema name must start with a letter and contain only lowercase letters, numbers, and underscores'
            })
    
    def save(self, *args, **kwargs):
        """Override save to ensure clean is called"""
        self.clean()
        super().save(*args, **kwargs)
    
    def create_schema(self):
        """Create the database schema for this tenant"""
        from django.core.management import call_command
        from django.db import connection
        
        with connection.cursor() as cursor:
            # Check if we're using PostgreSQL (required for schema support)
            if connection.vendor == 'postgresql':
                # Create the schema
                cursor.execute(f'CREATE SCHEMA IF NOT EXISTS "{self.schema_name}"')
                
                # Run migrations for the new schema
                call_command('migrate', '--run-syncdb', verbosity=0)
                
            else:
                # For SQLite or other databases, we'll create a separate database file
                # This is a simplified approach - in production, use PostgreSQL
                pass
    
    def delete_schema(self):
        """Delete the database schema for this tenant"""
        with connection.cursor() as cursor:
            if connection.vendor == 'postgresql':
                cursor.execute(f'DROP SCHEMA IF EXISTS "{self.schema_name}" CASCADE')
    
    def assign_admin(self, user):
        """Assign a user as admin for this tenant"""
        tenant_user, created = TenantUser.objects.get_or_create(
            tenant=self,
            user=user,
            defaults={'role': TenantUser.ADMIN}
        )
        if not created:
            tenant_user.role = TenantUser.ADMIN
            tenant_user.save()
        return tenant_user
    
    def get_admin_users(self):
        """Get all admin users for this tenant"""
        return User.objects.filter(
            tenant_memberships__tenant=self,
            tenant_memberships__role=TenantUser.ADMIN
        )
    
    def get_all_users(self):
        """Get all users for this tenant"""
        return User.objects.filter(tenant_memberships__tenant=self)
    
    def get_user_count(self):
        """Get the number of users in this tenant"""
        return self.get_all_users().count()
    
    def can_add_user(self):
        """Check if tenant can add more users"""
        return self.get_user_count() < self.max_users


class TenantUser(models.Model):
    """
    Association between tenants and users with roles.
    Users can belong to multiple tenants with different roles.
    """
    
    ADMIN = 'admin'
    MANAGER = 'manager'
    USER = 'user'
    READONLY = 'readonly'
    
    ROLE_CHOICES = [
        (ADMIN, 'Admin'),
        (MANAGER, 'Manager'),
        (USER, 'User'),
        (READONLY, 'Read Only'),
    ]
    
    tenant = models.ForeignKey(
        Tenant,
        on_delete=models.CASCADE,
        related_name='tenant_users'
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='tenant_memberships'
    )
    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default=USER
    )
    is_active = models.BooleanField(default=True)
    joined_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'tenants_tenantuser'
        unique_together = ['tenant', 'user']
        ordering = ['tenant__name', 'user__username']
    
    def __str__(self):
        return f"{self.user.username} - {self.tenant.name} ({self.role})"
    
    @property
    def is_admin(self):
        """Check if user is admin for this tenant"""
        return self.role == self.ADMIN
    
    @property
    def is_manager(self):
        """Check if user is manager or admin for this tenant"""
        return self.role in [self.ADMIN, self.MANAGER]


class TenantDomain(models.Model):
    """
    Custom domains for tenants.
    Allows tenants to use their own domain names.
    """
    tenant = models.ForeignKey(
        Tenant,
        on_delete=models.CASCADE,
        related_name='domains'
    )
    domain = models.CharField(
        max_length=253,
        unique=True,
        help_text="Custom domain for this tenant (e.g., insurance.company.com)"
    )
    is_primary = models.BooleanField(
        default=False,
        help_text="Whether this is the primary domain for the tenant"
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'tenants_tenantdomain'
        ordering = ['domain']
    
    def __str__(self):
        return f"{self.domain} -> {self.tenant.name}"
    
    def clean(self):
        """Validate domain"""
        super().clean()
        
        # Validate domain format
        domain_pattern = r'^[a-zA-Z0-9][a-zA-Z0-9-_.]*[a-zA-Z0-9]$'
        if not re.match(domain_pattern, self.domain):
            raise ValidationError({
                'domain': 'Invalid domain format'
            })
    
    def save(self, *args, **kwargs):
        """Override save to handle primary domain logic"""
        if self.is_primary:
            # Ensure only one primary domain per tenant
            TenantDomain.objects.filter(
                tenant=self.tenant,
                is_primary=True
            ).exclude(pk=self.pk).update(is_primary=False)
        
        self.clean()
        super().save(*args, **kwargs)


class TenantSettings(models.Model):
    """
    Tenant-specific settings and configurations.
    """
    tenant = models.OneToOneField(
        Tenant,
        on_delete=models.CASCADE,
        related_name='settings'
    )
    
    # Branding settings
    logo = models.ImageField(
        upload_to='tenant_logos/',
        null=True,
        blank=True,
        help_text="Tenant logo"
    )
    primary_color = models.CharField(
        max_length=7,
        default='#007bff',
        help_text="Primary brand color (hex code)"
    )
    secondary_color = models.CharField(
        max_length=7,
        default='#6c757d',
        help_text="Secondary brand color (hex code)"
    )
    
    # Feature flags
    enable_policies = models.BooleanField(default=True)
    enable_claims = models.BooleanField(default=True)
    enable_payments = models.BooleanField(default=True)
    enable_reports = models.BooleanField(default=True)
    enable_api = models.BooleanField(default=True)
    
    # Compliance settings
    require_fica_compliance = models.BooleanField(
        default=True,
        help_text="Require FICA compliance for this tenant"
    )
    require_popi_compliance = models.BooleanField(
        default=True,
        help_text="Require POPI Act compliance for this tenant"
    )
    
    # Notification settings
    admin_email = models.EmailField(
        blank=True,
        help_text="Admin email for tenant notifications"
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'tenants_tenantsettings'
    
    def __str__(self):
        return f"Settings for {self.tenant.name}"


# ACORD Industry Structure Models

class Carrier(models.Model):
    """
    Insurance Carrier model following ACORD standards.
    Carriers can manage multiple intermediary tenants and have cross-tenant access.
    """
    
    # Basic Information
    name = models.CharField(max_length=200, unique=True)
    legal_name = models.CharField(max_length=200)
    naic_code = models.CharField(
        max_length=10, 
        unique=True,
        help_text="NAIC (National Association of Insurance Commissioners) code"
    )
    am_best_rating = models.CharField(
        max_length=10,
        blank=True,
        help_text="AM Best financial strength rating"
    )
    
    # Contact Information
    address_line1 = models.CharField(max_length=100)
    address_line2 = models.CharField(max_length=100, blank=True)
    city = models.CharField(max_length=50)
    province = models.CharField(max_length=50, help_text="South African Province")
    postal_code = models.CharField(max_length=10)
    country = models.CharField(max_length=2, default='ZA')
    
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    website = models.URLField(blank=True)
    
    # Regulatory Information
    fsca_license_number = models.CharField(
        max_length=50,
        unique=True,
        help_text="FSCA (Financial Sector Conduct Authority) license number"
    )
    license_category = models.CharField(
        max_length=50,
        help_text="Type of insurance license (Life, Non-Life, etc.)"
    )
    
    # Business Details
    products_offered = models.JSONField(
        default=list,
        help_text="List of insurance products offered"
    )
    territories_covered = models.JSONField(
        default=list,
        help_text="Geographic territories covered"
    )
    
    # Financial Information
    authorized_capital = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        help_text="Authorized capital in ZAR"
    )
    solvency_ratio = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Solvency Capital Requirement ratio"
    )
    
    # System Settings
    is_active = models.BooleanField(default=True)
    enable_cross_tenant_access = models.BooleanField(
        default=True,
        help_text="Allow carrier users to access all intermediary tenants"
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'tenants_carrier'
        ordering = ['name']
    
    def __str__(self):
        return f"{self.name} (NAIC: {self.naic_code})"
    
    def get_intermediary_tenants(self):
        """Get all intermediary tenants for this carrier"""
        return Tenant.objects.filter(intermediary__carrier=self, is_active=True)
    
    def get_total_policies(self):
        """Get total policies across all intermediary tenants"""
        # This would aggregate policies from all intermediary tenants
        # Implementation depends on your policy model structure
        return 0
    
    def get_total_premium(self):
        """Get total premium across all intermediary tenants"""
        # This would aggregate premiums from all intermediary tenants
        # Implementation depends on your policy model structure
        return 0


class Intermediary(models.Model):
    """
    Insurance Intermediary model following ACORD standards.
    Represents brokers, agents, MGAs that operate within tenants.
    """
    
    BROKER = 'broker'
    AGENT = 'agent'
    MGA = 'mga'  # Managing General Agent
    WHOLESALER = 'wholesaler'
    
    INTERMEDIARY_TYPES = [
        (BROKER, 'Insurance Broker'),
        (AGENT, 'Insurance Agent'),
        (MGA, 'Managing General Agent'),
        (WHOLESALER, 'Wholesaler'),
    ]
    
    # Link to tenant (one-to-one relationship)
    tenant = models.OneToOneField(
        Tenant,
        on_delete=models.CASCADE,
        related_name='intermediary'
    )
    
    # Link to carrier
    carrier = models.ForeignKey(
        Carrier,
        on_delete=models.CASCADE,
        related_name='intermediaries'
    )
    
    # Basic Information
    intermediary_type = models.CharField(
        max_length=20,
        choices=INTERMEDIARY_TYPES,
        default=BROKER
    )
    legal_name = models.CharField(max_length=200)
    trading_name = models.CharField(max_length=200, blank=True)
    
    # Regulatory Information
    fsp_number = models.CharField(
        max_length=50,
        unique=True,
        help_text="FSP (Financial Services Provider) number"
    )
    key_individual = models.CharField(
        max_length=100,
        help_text="Key Individual responsible for the FSP"
    )
    
    # Contact Information
    address_line1 = models.CharField(max_length=100)
    address_line2 = models.CharField(max_length=100, blank=True)
    city = models.CharField(max_length=50)
    province = models.CharField(max_length=50)
    postal_code = models.CharField(max_length=10)
    
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    website = models.URLField(blank=True)
    
    # Business Arrangements
    commission_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        help_text="Default commission rate percentage"
    )
    override_commission_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Override commission rate if applicable"
    )
    
    # Territory and Products
    territories_authorized = models.JSONField(
        default=list,
        help_text="Geographic territories authorized to sell in"
    )
    products_authorized = models.JSONField(
        default=list,
        help_text="Products authorized to sell"
    )
    
    # Compliance
    compliance_status = models.CharField(
        max_length=20,
        choices=[
            ('compliant', 'Compliant'),
            ('non_compliant', 'Non-Compliant'),
            ('under_review', 'Under Review'),
            ('suspended', 'Suspended'),
        ],
        default='compliant'
    )
    last_audit_date = models.DateField(null=True, blank=True)
    next_audit_date = models.DateField(null=True, blank=True)
    
    # Financial
    credit_limit = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0,
        help_text="Credit limit for premium collection"
    )
    outstanding_balance = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0,
        help_text="Outstanding balance owed to carrier"
    )
    
    # Settings
    is_active = models.BooleanField(default=True)
    can_bind_coverage = models.BooleanField(
        default=False,
        help_text="Whether intermediary can bind coverage on behalf of carrier"
    )
    requires_carrier_approval = models.BooleanField(
        default=True,
        help_text="Whether policies require carrier approval"
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'tenants_intermediary'
        ordering = ['legal_name']
    
    def __str__(self):
        return f"{self.legal_name} ({self.get_intermediary_type_display()}) - {self.carrier.name}"
    
    def get_commission_due(self):
        """Calculate commission due for this intermediary"""
        # Implementation depends on your policy and transaction models
        return 0
    
    def get_policy_count(self):
        """Get number of active policies for this intermediary"""
        # Implementation depends on your policy model
        return 0
    
    def is_compliant(self):
        """Check if intermediary is in compliance"""
        return self.compliance_status == 'compliant'


class CarrierUser(models.Model):
    """
    Users who work for the carrier and have cross-tenant access.
    """
    
    UNDERWRITER = 'underwriter'
    CLAIMS_ADJUSTER = 'claims_adjuster'
    ACTUARIAL = 'actuarial'
    COMPLIANCE = 'compliance'
    FINANCE = 'finance'
    MANAGER = 'manager'
    EXECUTIVE = 'executive'
    
    ROLE_CHOICES = [
        (UNDERWRITER, 'Underwriter'),
        (CLAIMS_ADJUSTER, 'Claims Adjuster'),
        (ACTUARIAL, 'Actuarial'),
        (COMPLIANCE, 'Compliance Officer'),
        (FINANCE, 'Finance'),
        (MANAGER, 'Manager'),
        (EXECUTIVE, 'Executive'),
    ]
    
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='carrier_profile'
    )
    carrier = models.ForeignKey(
        Carrier,
        on_delete=models.CASCADE,
        related_name='carrier_users'
    )
    
    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default=UNDERWRITER
    )
    employee_id = models.CharField(max_length=20, unique=True)
    department = models.CharField(max_length=50)
    
    # Permissions
    can_set_premiums = models.BooleanField(default=False)
    can_approve_policies = models.BooleanField(default=False)
    can_handle_claims = models.BooleanField(default=False)
    can_manage_intermediaries = models.BooleanField(default=False)
    can_view_financials = models.BooleanField(default=False)
    can_access_all_tenants = models.BooleanField(default=True)
    
    # Territory restrictions
    territory_restrictions = models.JSONField(
        default=list,
        blank=True,
        help_text="List of territories this user is restricted to"
    )
    
    is_active = models.BooleanField(default=True)
    hired_date = models.DateField()
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'tenants_carrieruser'
        unique_together = ['carrier', 'employee_id']
    
    def __str__(self):
        return f"{self.user.get_full_name()} - {self.carrier.name} ({self.get_role_display()})"
    
    def get_accessible_tenants(self):
        """Get tenants this carrier user can access"""
        if self.can_access_all_tenants:
            return self.carrier.get_intermediary_tenants()
        else:
            # Implement territory-based restrictions
            return Tenant.objects.none()
    
    def can_access_tenant(self, tenant):
        """Check if user can access a specific tenant"""
        if not self.can_access_all_tenants:
            return False
        
        # Check if tenant belongs to this carrier
        try:
            return tenant.intermediary.carrier == self.carrier
        except Intermediary.DoesNotExist:
            return False
    
    @property
    def is_underwriter(self):
        return self.role == self.UNDERWRITER
    
    @property
    def is_claims_adjuster(self):
        return self.role == self.CLAIMS_ADJUSTER
    
    @property
    def is_manager_or_above(self):
        return self.role in [self.MANAGER, self.EXECUTIVE]


class IntermediaryRepresentative(models.Model):
    """
    Representatives working for intermediaries (brokers, agents, etc.).
    """
    
    REPRESENTATIVE = 'representative'
    SUPERVISOR = 'supervisor'
    MANAGER = 'manager'
    PRINCIPAL = 'principal'
    
    ROLE_CHOICES = [
        (REPRESENTATIVE, 'Representative'),
        (SUPERVISOR, 'Supervisor'),
        (MANAGER, 'Manager'),
        (PRINCIPAL, 'Principal'),
    ]
    
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='intermediary_profile'
    )
    intermediary = models.ForeignKey(
        Intermediary,
        on_delete=models.CASCADE,
        related_name='representatives'
    )
    
    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default=REPRESENTATIVE
    )
    
    # Regulatory Information
    fais_fit_and_proper = models.BooleanField(
        default=False,
        help_text="FAIS Fit and Proper certification status"
    )
    regulatory_exam_date = models.DateField(null=True, blank=True)
    cpe_credits = models.PositiveIntegerField(
        default=0,
        help_text="Continuing Professional Education credits"
    )
    
    # Business Information
    client_limit = models.PositiveIntegerField(
        default=100,
        help_text="Maximum number of clients this representative can manage"
    )
    territory_assigned = models.JSONField(
        default=list,
        help_text="Geographic territory assigned to this representative"
    )
    
    # Performance
    sales_target = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0,
        help_text="Annual sales target in ZAR"
    )
    commission_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        help_text="Commission rate percentage"
    )
    
    # Permissions within tenant
    can_create_policies = models.BooleanField(default=True)
    can_modify_policies = models.BooleanField(default=True)
    can_view_commissions = models.BooleanField(default=True)
    can_manage_clients = models.BooleanField(default=True)
    can_submit_claims = models.BooleanField(default=True)
    
    is_active = models.BooleanField(default=True)
    start_date = models.DateField()
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'tenants_intermediaryrepresentative'
    
    def __str__(self):
        return f"{self.user.get_full_name()} - {self.intermediary.legal_name} ({self.get_role_display()})"
    
    def get_client_count(self):
        """Get number of clients managed by this representative"""
        # Implementation depends on your client/policyholder model
        return 0
    
    def get_commission_earned(self):
        """Get commission earned by this representative"""
        # Implementation depends on your transaction model
        return 0
    
    def is_within_client_limit(self):
        """Check if representative is within client limit"""
        return self.get_client_count() < self.client_limit
    
    @property
    def is_principal(self):
        return self.role == self.PRINCIPAL
    
    @property
    def is_manager_or_above(self):
        return self.role in [self.MANAGER, self.PRINCIPAL]
