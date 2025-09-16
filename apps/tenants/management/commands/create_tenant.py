"""
Management command to create a new tenant.
"""
from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth.models import User
from django.db import transaction
from apps.tenants.models import Tenant, TenantSettings


class Command(BaseCommand):
    help = 'Create a new tenant with optional admin user assignment'
    
    def add_arguments(self, parser):
        parser.add_argument(
            'name',
            type=str,
            help='Tenant name'
        )
        parser.add_argument(
            'subdomain',
            type=str,
            help='Tenant subdomain'
        )
        parser.add_argument(
            '--admin-username',
            type=str,
            help='Username of the admin user to assign to this tenant'
        )
        parser.add_argument(
            '--admin-email',
            type=str,
            help='Email for the admin user (if creating new user)'
        )
        parser.add_argument(
            '--admin-password',
            type=str,
            help='Password for the admin user (if creating new user)'
        )
        parser.add_argument(
            '--description',
            type=str,
            help='Tenant description'
        )
        parser.add_argument(
            '--max-users',
            type=int,
            default=100,
            help='Maximum number of users for this tenant (default: 100)'
        )
        parser.add_argument(
            '--max-policies',
            type=int,
            default=10000,
            help='Maximum number of policies for this tenant (default: 10000)'
        )
        parser.add_argument(
            '--create-schema',
            action='store_true',
            help='Create database schema for the tenant'
        )
    
    def handle(self, *args, **options):
        name = options['name']
        subdomain = options['subdomain']
        admin_username = options.get('admin_username')
        admin_email = options.get('admin_email')
        admin_password = options.get('admin_password')
        description = options.get('description', f'Tenant for {name}')
        max_users = options['max_users']
        max_policies = options['max_policies']
        create_schema = options['create_schema']
        
        try:
            with transaction.atomic():
                # Check if tenant already exists
                if Tenant.objects.filter(name=name).exists():
                    raise CommandError(f'Tenant with name "{name}" already exists')
                
                if Tenant.objects.filter(subdomain=subdomain).exists():
                    raise CommandError(f'Tenant with subdomain "{subdomain}" already exists')
                
                # Handle admin user
                admin_user = None
                if admin_username:
                    try:
                        admin_user = User.objects.get(username=admin_username)
                        self.stdout.write(f'Using existing user: {admin_username}')
                    except User.DoesNotExist:
                        if admin_email and admin_password:
                            admin_user = User.objects.create_user(
                                username=admin_username,
                                email=admin_email,
                                password=admin_password,
                                is_staff=True  # Make them staff so they can access admin
                            )
                            self.stdout.write(f'Created new admin user: {admin_username}')
                        else:
                            raise CommandError(
                                f'User "{admin_username}" does not exist. '
                                'Provide --admin-email and --admin-password to create it.'
                            )
                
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
                settings = TenantSettings.objects.create(
                    tenant=tenant,
                    admin_email=admin_email or ''
                )
                
                # Assign admin user if provided
                if admin_user:
                    tenant_user = tenant.assign_admin(admin_user)
                    self.stdout.write(
                        f'Assigned {admin_user.username} as admin for tenant {tenant.name}'
                    )
                
                # Create schema if requested
                if create_schema:
                    try:
                        tenant.create_schema()
                        self.stdout.write(f'Created database schema: {tenant.schema_name}')
                    except Exception as e:
                        self.stdout.write(
                            self.style.WARNING(f'Failed to create schema: {str(e)}')
                        )
                
                self.stdout.write(
                    self.style.SUCCESS(
                        f'Successfully created tenant "{name}" with subdomain "{subdomain}"'
                    )
                )
                
                # Print tenant information
                self.stdout.write('\nTenant Information:')
                self.stdout.write(f'  Name: {tenant.name}')
                self.stdout.write(f'  Subdomain: {tenant.subdomain}')
                self.stdout.write(f'  Schema: {tenant.schema_name}')
                self.stdout.write(f'  Max Users: {tenant.max_users}')
                self.stdout.write(f'  Max Policies: {tenant.max_policies}')
                self.stdout.write(f'  URL: http://{subdomain}.localhost:8000/')
                
                if admin_user:
                    self.stdout.write(f'  Admin User: {admin_user.username}')
        
        except Exception as e:
            raise CommandError(f'Error creating tenant: {str(e)}')