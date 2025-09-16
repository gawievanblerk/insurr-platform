"""
Management command to list all tenants.
"""
from django.core.management.base import BaseCommand
from apps.tenants.models import Tenant


class Command(BaseCommand):
    help = 'List all tenants in the system'
    
    def add_arguments(self, parser):
        parser.add_argument(
            '--active-only',
            action='store_true',
            help='Show only active tenants'
        )
        parser.add_argument(
            '--detailed',
            action='store_true',
            help='Show detailed information about each tenant'
        )
    
    def handle(self, *args, **options):
        active_only = options.get('active_only', False)
        detailed = options.get('detailed', False)
        
        # Get tenants
        queryset = Tenant.objects.all()
        if active_only:
            queryset = queryset.filter(is_active=True)
        
        tenants = queryset.order_by('name')
        
        if not tenants:
            self.stdout.write('No tenants found.')
            return
        
        self.stdout.write(f'Found {tenants.count()} tenant(s):')
        self.stdout.write('')
        
        for tenant in tenants:
            status = 'ACTIVE' if tenant.is_active else 'INACTIVE'
            
            if detailed:
                # Detailed view
                self.stdout.write(f'Tenant: {tenant.name}')
                self.stdout.write(f'  Subdomain: {tenant.subdomain}')
                self.stdout.write(f'  Schema: {tenant.schema_name}')
                self.stdout.write(f'  Status: {status}')
                self.stdout.write(f'  Users: {tenant.get_user_count()}/{tenant.max_users}')
                self.stdout.write(f'  Max Policies: {tenant.max_policies}')
                self.stdout.write(f'  Created: {tenant.created_at.strftime("%Y-%m-%d %H:%M")}')
                self.stdout.write(f'  URL: http://{tenant.subdomain}.localhost:8000/')
                
                # Show admin users
                admin_users = tenant.get_admin_users()
                if admin_users:
                    admin_list = ', '.join([u.username for u in admin_users])
                    self.stdout.write(f'  Admins: {admin_list}')
                else:
                    self.stdout.write('  Admins: None')
                
                if tenant.description:
                    self.stdout.write(f'  Description: {tenant.description}')
                
                self.stdout.write('')
            else:
                # Simple view
                user_count = tenant.get_user_count()
                self.stdout.write(
                    f'  {tenant.name} ({tenant.subdomain}) - {status} - '
                    f'{user_count} users - http://{tenant.subdomain}.localhost:8000/'
                )