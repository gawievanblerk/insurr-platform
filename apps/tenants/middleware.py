"""
Multi-tenant middleware for schema-based tenant isolation.
"""
from django.db import connection
from django.http import Http404
from django.core.cache import cache
from django.conf import settings
from django.utils.deprecation import MiddlewareMixin
from .models import Tenant, TenantDomain, CarrierUser, IntermediaryRepresentative
import threading

# Thread-local storage for tenant information
_thread_locals = threading.local()


class TenantMiddleware(MiddlewareMixin):
    """
    Middleware to handle tenant resolution and schema switching.
    
    This middleware:
    1. Identifies the tenant from the request (subdomain or custom domain)
    2. Sets the database schema for the request
    3. Makes tenant information available throughout the request
    """
    
    def process_request(self, request):
        """Process incoming request to determine tenant"""
        
        # Skip tenant resolution for admin, static files, and media
        if self._should_skip_tenant_resolution(request):
            return None
        
        # Get the tenant from the request
        tenant = self._get_tenant_from_request(request)
        
        if not tenant:
            # No tenant found - this could be a 404 or redirect to a default
            if getattr(settings, 'TENANT_REQUIRE_TENANT', True):
                raise Http404("Tenant not found")
            return None
        
        # Store tenant in thread-local storage
        set_current_tenant(tenant)
        
        # Add tenant to request for easy access
        request.tenant = tenant
        
        # Check user type and permissions
        self._set_user_context(request, tenant)
        
        # Switch to tenant schema
        self._set_tenant_schema(tenant)
        
        return None
    
    def process_response(self, request, response):
        """Clean up after request"""
        # Reset schema to public/default after request
        self._reset_schema()
        
        # Clear tenant from thread-local storage
        clear_current_tenant()
        
        return response
    
    def process_exception(self, request, exception):
        """Clean up on exception"""
        self._reset_schema()
        clear_current_tenant()
        return None
    
    def _should_skip_tenant_resolution(self, request):
        """Check if we should skip tenant resolution for this request"""
        path = request.path_info
        
        # Skip for admin URLs (super admin access)
        if path.startswith('/admin/'):
            return True
        
        # Skip for static and media files
        if path.startswith('/static/') or path.startswith('/media/'):
            return True
        
        # Skip for health checks and monitoring
        if path.startswith('/health/'):
            return True
        
        # Skip for API documentation (if not tenant-specific)
        if path.startswith('/api/docs/') or path.startswith('/api/schema/'):
            return True
        
        return False
    
    def _get_tenant_from_request(self, request):
        """Extract tenant from request based on domain/subdomain"""
        
        # Get the host from the request
        host = request.get_host()
        
        # Remove port if present
        if ':' in host:
            host = host.split(':')[0]
        
        # Try to get tenant from cache first
        cache_key = f"tenant_host_{host}"
        tenant = cache.get(cache_key)
        
        if tenant is not None:
            return tenant if tenant != 'NOT_FOUND' else None
        
        # Try custom domain first
        try:
            domain = TenantDomain.objects.select_related('tenant').get(
                domain=host,
                is_active=True,
                tenant__is_active=True
            )
            tenant = domain.tenant
            
            # Cache the result
            cache.set(cache_key, tenant, timeout=300)  # 5 minutes
            return tenant
            
        except TenantDomain.DoesNotExist:
            pass
        
        # Try subdomain
        subdomain = self._extract_subdomain(host)
        if subdomain:
            try:
                tenant = Tenant.objects.get(
                    subdomain=subdomain,
                    is_active=True
                )
                
                # Cache the result
                cache.set(cache_key, tenant, timeout=300)  # 5 minutes
                return tenant
                
            except Tenant.DoesNotExist:
                pass
        
        # Cache negative result to avoid repeated DB queries
        cache.set(cache_key, 'NOT_FOUND', timeout=60)  # 1 minute
        return None
    
    def _extract_subdomain(self, host):
        """Extract subdomain from host"""
        
        # Get the main domain from settings
        main_domain = getattr(settings, 'TENANT_MAIN_DOMAIN', 'insurr.com')
        
        # If host is exactly the main domain, no subdomain
        if host == main_domain:
            return None
        
        # If host ends with the main domain, extract subdomain
        if host.endswith('.' + main_domain):
            subdomain = host[:-len('.' + main_domain)]
            
            # Only return if it's a single-level subdomain (no dots)
            if '.' not in subdomain:
                return subdomain
        
        return None
    
    def _set_tenant_schema(self, tenant):
        """Set the database schema for the tenant"""
        
        # For PostgreSQL, set the search path
        if connection.vendor == 'postgresql':
            with connection.cursor() as cursor:
                cursor.execute(
                    'SET search_path TO %s, public',
                    [tenant.schema_name]
                )
        
        # For other databases, we might need different approaches
        # For now, we'll store the tenant info for the ORM to use
        
        # Store tenant schema in connection
        connection.tenant_schema = tenant.schema_name
        connection.tenant = tenant
    
    def _reset_schema(self):
        """Reset database schema to default"""
        
        if connection.vendor == 'postgresql':
            with connection.cursor() as cursor:
                cursor.execute('SET search_path TO public')
        
        # Clear tenant info from connection
        if hasattr(connection, 'tenant_schema'):
            delattr(connection, 'tenant_schema')
        if hasattr(connection, 'tenant'):
            delattr(connection, 'tenant')
    
    def _set_user_context(self, request, tenant):
        """Set user context based on their role (Carrier user or Intermediary user)"""
        
        if not request.user.is_authenticated:
            return
        
        # Check if user is a carrier user
        try:
            carrier_user = CarrierUser.objects.get(user=request.user, is_active=True)
            request.user_type = 'carrier'
            request.carrier_user = carrier_user
            request.user_permissions = {
                'can_set_premiums': carrier_user.can_set_premiums,
                'can_approve_policies': carrier_user.can_approve_policies,
                'can_handle_claims': carrier_user.can_handle_claims,
                'can_manage_intermediaries': carrier_user.can_manage_intermediaries,
                'can_view_financials': carrier_user.can_view_financials,
                'can_access_all_tenants': carrier_user.can_access_all_tenants,
                'can_access_tenant': carrier_user.can_access_tenant(tenant)
            }
            return
        except CarrierUser.DoesNotExist:
            pass
        
        # Check if user is an intermediary representative
        try:
            intermediary_rep = IntermediaryRepresentative.objects.get(
                user=request.user, 
                is_active=True
            )
            request.user_type = 'intermediary'
            request.intermediary_representative = intermediary_rep
            request.user_permissions = {
                'can_create_policies': intermediary_rep.can_create_policies,
                'can_modify_policies': intermediary_rep.can_modify_policies,
                'can_view_commissions': intermediary_rep.can_view_commissions,
                'can_manage_clients': intermediary_rep.can_manage_clients,
                'can_submit_claims': intermediary_rep.can_submit_claims,
                'can_access_tenant': intermediary_rep.intermediary.tenant == tenant,
                'is_principal': intermediary_rep.is_principal,
                'is_manager': intermediary_rep.is_manager_or_above
            }
            return
        except IntermediaryRepresentative.DoesNotExist:
            pass
        
        # Default user (regular tenant user)
        request.user_type = 'tenant'
        request.user_permissions = {
            'can_access_tenant': True,  # Basic access if they're in the tenant
        }


# Utility functions for accessing current tenant

def set_current_tenant(tenant):
    """Set the current tenant in thread-local storage"""
    _thread_locals.tenant = tenant


def get_current_tenant():
    """Get the current tenant from thread-local storage"""
    return getattr(_thread_locals, 'tenant', None)


def clear_current_tenant():
    """Clear the current tenant from thread-local storage"""
    if hasattr(_thread_locals, 'tenant'):
        delattr(_thread_locals, 'tenant')


class TenantDatabaseRouter:
    """
    Database router to handle multi-tenant database routing.
    
    This router ensures that:
    1. Tenant models are always in the default database
    2. Tenant-specific models use the appropriate schema
    """
    
    # Models that should always use the default database (public schema)
    TENANT_MODELS = [
        'tenants.tenant',
        'tenants.tenantuser', 
        'tenants.tenantdomain',
        'tenants.tenantsettings',
        'auth.user',
        'auth.group',
        'auth.permission',
        'contenttypes.contenttype',
        'sessions.session',
        'admin.logentry',
    ]
    
    def db_for_read(self, model, **hints):
        """Determine which database to read from"""
        
        # Always use default for tenant management models
        if self._is_tenant_model(model):
            return 'default'
        
        # For tenant-specific models, use default (schema handled by middleware)
        return 'default'
    
    def db_for_write(self, model, **hints):
        """Determine which database to write to"""
        
        # Always use default for tenant management models
        if self._is_tenant_model(model):
            return 'default'
        
        # For tenant-specific models, use default (schema handled by middleware)
        return 'default'
    
    def allow_relation(self, obj1, obj2, **hints):
        """Allow relations if models are in the same tenant or are tenant models"""
        
        # Always allow relations between tenant management models
        if (self._is_tenant_model(obj1._meta.model) and 
            self._is_tenant_model(obj2._meta.model)):
            return True
        
        # Allow relations within the same tenant
        tenant1 = getattr(obj1, '_tenant', None)
        tenant2 = getattr(obj2, '_tenant', None)
        
        if tenant1 and tenant2:
            return tenant1 == tenant2
        
        # Allow by default
        return True
    
    def allow_migrate(self, db, app_label, model_name=None, **hints):
        """Control which models get migrated to which database"""
        
        # Always migrate tenant models to default database
        if app_label == 'tenants':
            return db == 'default'
        
        # Migrate other models to default database too (schema separation handled differently)
        return db == 'default'
    
    def _is_tenant_model(self, model):
        """Check if a model is a tenant management model"""
        model_key = f"{model._meta.app_label}.{model._meta.model_name}"
        return model_key.lower() in [m.lower() for m in self.TENANT_MODELS]


class TenantContextMiddleware(MiddlewareMixin):
    """
    Additional middleware to add tenant context to templates and views.
    """
    
    def process_request(self, request):
        """Add tenant context to request"""
        
        # Skip if no tenant
        if not hasattr(request, 'tenant') or not request.tenant:
            return None
        
        # Add tenant settings to request
        try:
            request.tenant_settings = request.tenant.settings
        except:
            request.tenant_settings = None
        
        return None
    
    def process_template_response(self, request, response):
        """Add tenant context to template context"""
        
        if hasattr(response, 'context_data') and hasattr(request, 'tenant'):
            if response.context_data is None:
                response.context_data = {}
            
            response.context_data.update({
                'current_tenant': request.tenant,
                'tenant_settings': getattr(request, 'tenant_settings', None),
            })
        
        return response