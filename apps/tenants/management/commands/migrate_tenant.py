"""
Management command to run migrations for a specific tenant.
"""
from django.core.management.base import BaseCommand, CommandError
from django.core.management import call_command
from django.db import connection
from apps.tenants.models import Tenant


class Command(BaseCommand):
    help = 'Run migrations for a specific tenant schema'
    
    def add_arguments(self, parser):
        parser.add_argument(
            'tenant',
            type=str,
            help='Tenant subdomain or name'
        )
        parser.add_argument(
            '--app',
            type=str,
            help='Specific app to migrate'
        )
        parser.add_argument(
            '--fake',
            action='store_true',
            help='Mark migrations as run without actually running them'
        )
        parser.add_argument(
            '--fake-initial',
            action='store_true',
            help='Mark initial migrations as already applied'
        )
    
    def handle(self, *args, **options):
        tenant_identifier = options['tenant']
        app = options.get('app')
        fake = options.get('fake', False)
        fake_initial = options.get('fake_initial', False)
        
        try:
            # Find tenant by subdomain or name
            try:
                tenant = Tenant.objects.get(subdomain=tenant_identifier)
            except Tenant.DoesNotExist:
                try:
                    tenant = Tenant.objects.get(name=tenant_identifier)
                except Tenant.DoesNotExist:
                    raise CommandError(f'Tenant "{tenant_identifier}" not found')
            
            self.stdout.write(f'Running migrations for tenant: {tenant.name} ({tenant.subdomain})')
            self.stdout.write(f'Schema: {tenant.schema_name}')
            
            # Set schema for PostgreSQL
            if connection.vendor == 'postgresql':
                with connection.cursor() as cursor:
                    cursor.execute(f'SET search_path TO {tenant.schema_name}, public')
                    self.stdout.write(f'Set search path to: {tenant.schema_name}, public')
            
            # Prepare migration arguments
            migrate_args = []
            migrate_kwargs = {
                'verbosity': 2,
                'interactive': False,
            }
            
            if app:
                migrate_args.append(app)
            
            if fake:
                migrate_kwargs['fake'] = True
            
            if fake_initial:
                migrate_kwargs['fake_initial'] = True
            
            # Run migrations
            self.stdout.write('Running migrations...')
            call_command('migrate', *migrate_args, **migrate_kwargs)
            
            self.stdout.write(
                self.style.SUCCESS(
                    f'Successfully completed migrations for tenant {tenant.name}'
                )
            )
            
        except Exception as e:
            raise CommandError(f'Error running migrations: {str(e)}')
        
        finally:
            # Reset schema to public
            if connection.vendor == 'postgresql':
                with connection.cursor() as cursor:
                    cursor.execute('SET search_path TO public')