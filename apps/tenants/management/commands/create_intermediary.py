"""
Management command to create a new insurance intermediary and link it to a tenant.
"""
from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth.models import User
from django.db import transaction
from apps.tenants.models import Carrier, Intermediary, Tenant, IntermediaryRepresentative
from datetime import date


class Command(BaseCommand):
    help = 'Create a new insurance intermediary (Broker/Agent/MGA) and link to tenant'
    
    def add_arguments(self, parser):
        parser.add_argument(
            'tenant_subdomain',
            type=str,
            help='Subdomain of the existing tenant'
        )
        parser.add_argument(
            'carrier_naic',
            type=str,
            help='NAIC code of the carrier'
        )
        parser.add_argument(
            'legal_name',
            type=str,
            help='Legal name of the intermediary'
        )
        parser.add_argument(
            'fsp_number',
            type=str,
            help='FSP (Financial Services Provider) number'
        )
        parser.add_argument(
            'key_individual',
            type=str,
            help='Key Individual responsible for the FSP'
        )
        parser.add_argument(
            '--intermediary-type',
            type=str,
            choices=['broker', 'agent', 'mga', 'wholesaler'],
            default='broker',
            help='Type of intermediary (default: broker)'
        )
        parser.add_argument(
            '--trading-name',
            type=str,
            help='Trading name (if different from legal name)'
        )
        parser.add_argument(
            '--address',
            type=str,
            required=True,
            help='Street address'
        )
        parser.add_argument(
            '--city',
            type=str,
            required=True,
            help='City'
        )
        parser.add_argument(
            '--province',
            type=str,
            required=True,
            help='South African province'
        )
        parser.add_argument(
            '--postal-code',
            type=str,
            required=True,
            help='Postal code'
        )
        parser.add_argument(
            '--phone',
            type=str,
            required=True,
            help='Phone number'
        )
        parser.add_argument(
            '--email',
            type=str,
            required=True,
            help='Email address'
        )
        parser.add_argument(
            '--commission-rate',
            type=float,
            default=10.0,
            help='Commission rate percentage (default: 10.0)'
        )
        parser.add_argument(
            '--credit-limit',
            type=float,
            default=100000.0,
            help='Credit limit in ZAR (default: 100,000)'
        )
        parser.add_argument(
            '--principal-username',
            type=str,
            help='Username for intermediary principal'
        )
        parser.add_argument(
            '--principal-email',
            type=str,
            help='Email for intermediary principal'
        )
        parser.add_argument(
            '--principal-password',
            type=str,
            help='Password for intermediary principal'
        )
    
    def handle(self, *args, **options):
        tenant_subdomain = options['tenant_subdomain']
        carrier_naic = options['carrier_naic']
        legal_name = options['legal_name']
        fsp_number = options['fsp_number']
        key_individual = options['key_individual']
        intermediary_type = options['intermediary_type']
        trading_name = options.get('trading_name', '')
        address = options['address']
        city = options['city']
        province = options['province']
        postal_code = options['postal_code']
        phone = options['phone']
        email = options['email']
        commission_rate = options['commission_rate']
        credit_limit = options['credit_limit']
        
        principal_username = options.get('principal_username')
        principal_email = options.get('principal_email')
        principal_password = options.get('principal_password')
        
        try:
            with transaction.atomic():
                # Find tenant
                try:
                    tenant = Tenant.objects.get(subdomain=tenant_subdomain)
                except Tenant.DoesNotExist:
                    raise CommandError(f'Tenant with subdomain "{tenant_subdomain}" not found')
                
                # Find carrier
                try:
                    carrier = Carrier.objects.get(naic_code=carrier_naic)
                except Carrier.DoesNotExist:
                    raise CommandError(f'Carrier with NAIC code "{carrier_naic}" not found')
                
                # Check if intermediary already exists
                if Intermediary.objects.filter(tenant=tenant).exists():
                    raise CommandError(f'Tenant "{tenant.name}" already has an intermediary assigned')
                
                if Intermediary.objects.filter(fsp_number=fsp_number).exists():
                    raise CommandError(f'Intermediary with FSP number "{fsp_number}" already exists')
                
                # Create intermediary
                intermediary = Intermediary.objects.create(
                    tenant=tenant,
                    carrier=carrier,
                    intermediary_type=intermediary_type,
                    legal_name=legal_name,
                    trading_name=trading_name,
                    fsp_number=fsp_number,
                    key_individual=key_individual,
                    address_line1=address,
                    city=city,
                    province=province,
                    postal_code=postal_code,
                    phone=phone,
                    email=email,
                    commission_rate=commission_rate,
                    credit_limit=credit_limit,
                    territories_authorized=['South Africa'],
                    products_authorized=['Funeral Insurance', 'Life Insurance'],
                    compliance_status='compliant',
                    is_active=True,
                    can_bind_coverage=False,
                    requires_carrier_approval=True
                )
                
                self.stdout.write(
                    self.style.SUCCESS(
                        f'Successfully created {intermediary.get_intermediary_type_display()}: "{legal_name}"'
                    )
                )
                
                # Create principal user if provided
                if principal_username and principal_email and principal_password:
                    # Check if user exists
                    try:
                        principal_user = User.objects.get(username=principal_username)
                        self.stdout.write(f'Using existing user: {principal_username}')
                    except User.DoesNotExist:
                        principal_user = User.objects.create_user(
                            username=principal_username,
                            email=principal_email,
                            password=principal_password,
                            first_name=key_individual.split()[0] if ' ' in key_individual else key_individual,
                            last_name=' '.join(key_individual.split()[1:]) if ' ' in key_individual else '',
                            is_staff=True
                        )
                        self.stdout.write(f'Created new principal user: {principal_username}')
                    
                    # Create intermediary representative profile
                    representative = IntermediaryRepresentative.objects.create(
                        user=principal_user,
                        intermediary=intermediary,
                        role=IntermediaryRepresentative.PRINCIPAL,
                        fais_fit_and_proper=True,
                        cpe_credits=30,
                        client_limit=500,
                        territory_assigned=['South Africa'],
                        sales_target=1000000.00,  # R1M target
                        commission_rate=commission_rate,
                        can_create_policies=True,
                        can_modify_policies=True,
                        can_view_commissions=True,
                        can_manage_clients=True,
                        can_submit_claims=True,
                        is_active=True,
                        start_date=date.today()
                    )
                    
                    # Also assign them as tenant admin
                    tenant.assign_admin(principal_user)
                    
                    self.stdout.write(
                        self.style.SUCCESS(
                            f'Created principal profile and tenant admin access for {principal_user.username}'
                        )
                    )
                
                # Print intermediary information
                self.stdout.write('\nIntermediary Information:')
                self.stdout.write(f'  Legal Name: {intermediary.legal_name}')
                self.stdout.write(f'  Type: {intermediary.get_intermediary_type_display()}')
                self.stdout.write(f'  FSP Number: {intermediary.fsp_number}')
                self.stdout.write(f'  Key Individual: {intermediary.key_individual}')
                self.stdout.write(f'  Carrier: {intermediary.carrier.name}')
                self.stdout.write(f'  Tenant: {intermediary.tenant.name} ({intermediary.tenant.subdomain})')
                self.stdout.write(f'  Commission Rate: {intermediary.commission_rate}%')
                self.stdout.write(f'  Credit Limit: R{intermediary.credit_limit:,.2f}')
                self.stdout.write(f'  Location: {intermediary.city}, {intermediary.province}')
                self.stdout.write(f'  Compliance Status: {intermediary.compliance_status}')
                self.stdout.write(f'  Can Bind Coverage: {intermediary.can_bind_coverage}')
                self.stdout.write(f'  Requires Carrier Approval: {intermediary.requires_carrier_approval}')
                
                if principal_username:
                    self.stdout.write(f'  Principal User: {principal_username}')
                    self.stdout.write(f'  Tenant URL: http://{tenant.subdomain}.localhost:8000/')
        
        except Exception as e:
            raise CommandError(f'Error creating intermediary: {str(e)}')