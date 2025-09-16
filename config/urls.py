"""
URL configuration for Insurr Platform project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.http import JsonResponse
from django.shortcuts import render

def home_view(request):
    """Simple home page view."""
    return render(request, 'home.html')

def api_info_view(request):
    """API information endpoint."""
    return JsonResponse({
        'message': 'Welcome to Insurr Platform API',
        'version': '1.0.0',
        'status': 'active',
        'endpoints': {
            'authentication': '/api/auth/',
            'policies': {
                'policy_types': '/api/v1/policies/policy-types/',
                'policy_holders': '/api/v1/policies/policy-holders/',
                'policies': '/api/v1/policies/policies/',
                'beneficiaries': '/api/v1/policies/beneficiaries/',
                'active_policies': '/api/v1/policies/policies/active/',
            }
        },
        'admin': '/admin/',
        'documentation': 'Full REST API with filtering, pagination, and permissions'
    })

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view, name='home'),
    path('dashboard/', include('apps.dashboard.urls')),
    path('api/', api_info_view, name='api-info'),
    path('api/v1/policies/', include('apps.policies.urls')),
    path('api/auth/', include('rest_framework.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)