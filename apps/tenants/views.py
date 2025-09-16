from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.contrib.auth.models import User
from django.db import transaction
from .models import Tenant, TenantUser, TenantSettings
from .middleware import get_current_tenant


def tenant_required(view_func):
    """Decorator to ensure a tenant is available for the request"""
    def wrapper(request, *args, **kwargs):
        if not hasattr(request, 'tenant') or not request.tenant:
            messages.error(request, 'Tenant not found. Please access through a valid tenant domain.')
            return redirect('/')
        return view_func(request, *args, **kwargs)
    return wrapper


def tenant_admin_required(view_func):
    """Decorator to ensure user is admin for the current tenant"""
    def wrapper(request, *args, **kwargs):
        if not hasattr(request, 'tenant') or not request.tenant:
            messages.error(request, 'Tenant not found.')
            return redirect('/')
        
        if not request.user.is_authenticated:
            messages.error(request, 'Please log in to access this page.')
            return redirect('login')
        
        try:
            tenant_user = TenantUser.objects.get(
                tenant=request.tenant,
                user=request.user,
                is_active=True
            )
            if not tenant_user.is_admin:
                messages.error(request, 'You do not have admin permissions for this tenant.')
                return redirect('dashboard')
        except TenantUser.DoesNotExist:
            messages.error(request, 'You are not authorized to access this tenant.')
            return redirect('/')
        
        return view_func(request, *args, **kwargs)
    return wrapper


@tenant_required
def tenant_dashboard(request):
    """Dashboard view for tenant users"""
    tenant = request.tenant
    
    # Get user's role in this tenant
    user_role = None
    if request.user.is_authenticated:
        try:
            tenant_user = TenantUser.objects.get(
                tenant=tenant,
                user=request.user,
                is_active=True
            )
            user_role = tenant_user.role
        except TenantUser.DoesNotExist:
            messages.warning(request, 'You are not authorized for this tenant.')
            return redirect('/')
    
    context = {
        'tenant': tenant,
        'user_role': user_role,
        'tenant_settings': getattr(request, 'tenant_settings', None),
    }
    
    return render(request, 'tenants/dashboard.html', context)


@tenant_admin_required
def tenant_admin_panel(request):
    """Admin panel for tenant administrators"""
    tenant = request.tenant
    
    # Get tenant statistics
    total_users = tenant.get_user_count()
    admin_users = tenant.get_admin_users().count()
    
    # Get recent users
    recent_users = TenantUser.objects.filter(
        tenant=tenant,
        is_active=True
    ).select_related('user').order_by('-joined_at')[:10]
    
    context = {
        'tenant': tenant,
        'total_users': total_users,
        'admin_users': admin_users,
        'recent_users': recent_users,
        'can_add_users': tenant.can_add_user(),
        'tenant_settings': getattr(request, 'tenant_settings', None),
    }
    
    return render(request, 'tenants/admin_panel.html', context)


@staff_member_required
@require_http_methods(["GET", "POST"])
def create_tenant_view(request):
    """View for super admins to create new tenants"""
    
    if request.method == 'POST':
        try:
            with transaction.atomic():
                # Extract form data
                name = request.POST.get('name')
                subdomain = request.POST.get('subdomain')
                description = request.POST.get('description', '')
                admin_username = request.POST.get('admin_username')
                admin_email = request.POST.get('admin_email')
                admin_password = request.POST.get('admin_password')
                max_users = int(request.POST.get('max_users', 100))
                max_policies = int(request.POST.get('max_policies', 10000))
                
                # Validation
                if not name or not subdomain:
                    messages.error(request, 'Name and subdomain are required.')
                    return redirect('create_tenant')
                
                if Tenant.objects.filter(name=name).exists():
                    messages.error(request, f'Tenant with name "{name}" already exists.')
                    return redirect('create_tenant')
                
                if Tenant.objects.filter(subdomain=subdomain).exists():
                    messages.error(request, f'Tenant with subdomain "{subdomain}" already exists.')
                    return redirect('create_tenant')
                
                # Handle admin user
                admin_user = None
                if admin_username:
                    try:
                        admin_user = User.objects.get(username=admin_username)
                    except User.DoesNotExist:
                        if admin_email and admin_password:
                            admin_user = User.objects.create_user(
                                username=admin_username,
                                email=admin_email,
                                password=admin_password,
                                is_staff=True
                            )
                            messages.success(request, f'Created new admin user: {admin_username}')
                        else:
                            messages.error(request, 'Admin user not found. Provide email and password to create new user.')
                            return redirect('create_tenant')
                
                # Create tenant
                tenant = Tenant.objects.create(
                    name=name,
                    subdomain=subdomain,
                    description=description,
                    max_users=max_users,
                    max_policies=max_policies,
                    is_active=True
                )
                
                # Create tenant settings
                TenantSettings.objects.create(
                    tenant=tenant,
                    admin_email=admin_email or ''
                )
                
                # Assign admin user
                if admin_user:
                    tenant.assign_admin(admin_user)
                    messages.success(request, f'Assigned {admin_user.username} as admin for {tenant.name}')
                
                messages.success(request, f'Successfully created tenant "{name}" with subdomain "{subdomain}"')
                return redirect('list_tenants')
                
        except Exception as e:
            messages.error(request, f'Error creating tenant: {str(e)}')
            return redirect('create_tenant')
    
    # GET request - show form
    context = {
        'users': User.objects.filter(is_active=True).order_by('username'),
    }
    return render(request, 'tenants/create_tenant.html', context)


@staff_member_required
def list_tenants_view(request):
    """View for super admins to list all tenants"""
    
    tenants = Tenant.objects.all().order_by('name')
    
    # Add user counts to each tenant
    for tenant in tenants:
        tenant.user_count = tenant.get_user_count()
        tenant.admin_count = tenant.get_admin_users().count()
    
    context = {
        'tenants': tenants,
    }
    return render(request, 'tenants/list_tenants.html', context)


@staff_member_required
@require_http_methods(["POST"])
def assign_tenant_admin(request, tenant_id):
    """Assign a user as admin to a tenant"""
    
    try:
        tenant = Tenant.objects.get(id=tenant_id)
        user_id = request.POST.get('user_id')
        user = User.objects.get(id=user_id)
        
        # Check if tenant can add more users
        if not tenant.can_add_user():
            return JsonResponse({
                'success': False,
                'error': f'Tenant has reached maximum user limit ({tenant.max_users})'
            })
        
        # Assign admin role
        tenant_user = tenant.assign_admin(user)
        
        return JsonResponse({
            'success': True,
            'message': f'Successfully assigned {user.username} as admin for {tenant.name}'
        })
        
    except Tenant.DoesNotExist:
        return JsonResponse({'success': False, 'error': 'Tenant not found'})
    except User.DoesNotExist:
        return JsonResponse({'success': False, 'error': 'User not found'})
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)})


def tenant_login_view(request):
    """Tenant-specific login view"""
    
    # Check if we have a tenant
    if not hasattr(request, 'tenant') or not request.tenant:
        messages.error(request, 'Please access through a valid tenant domain.')
        return redirect('/')
    
    tenant = request.tenant
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        # Authenticate user
        user = authenticate(request, username=username, password=password)
        
        if user:
            # Check if user is authorized for this tenant
            try:
                tenant_user = TenantUser.objects.get(
                    tenant=tenant,
                    user=user,
                    is_active=True
                )
                
                # Log in the user
                login(request, user)
                messages.success(request, f'Welcome to {tenant.name}!')
                
                # Redirect based on role
                if tenant_user.is_admin:
                    return redirect('tenant_admin_panel')
                else:
                    return redirect('tenant_dashboard')
                    
            except TenantUser.DoesNotExist:
                messages.error(request, 'You are not authorized to access this tenant.')
        else:
            messages.error(request, 'Invalid username or password.')
    
    context = {
        'tenant': tenant,
        'tenant_settings': getattr(request, 'tenant_settings', None),
    }
    return render(request, 'tenants/login.html', context)
