"""
Management command to create a new insurance carrier.
"""
from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth.models import User
from django.db import transaction
from apps.tenants.models import Carrier, CarrierUser
from datetime import date


class Command(BaseCommand):
    help = 'Create a new insurance carrier with ACORD compliance'
    
    def add_arguments(self, parser):
        parser.add_argument(
            'name',
            type=str,
            help='Carrier name'
        )
        parser.add_argument(
            'legal_name',
            type=str,
            help='Legal name of the carrier'
        )
        parser.add_argument(
            'naic_code',
            type=str,
            help='NAIC code'
        )
        parser.add_argument(
            'fsca_license',
            type=str,
            help='FSCA license number'
        )
        parser.add_argument(
            '--license-category',
            type=str,
            default='Life Insurance',
            help='License category (default: Life Insurance)'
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
            '--authorized-capital',
            type=float,
            default=1000000.00,
            help='Authorized capital in ZAR (default: 1,000,000)'
        )
        parser.add_argument(
            '--admin-username',
            type=str,
            help='Username for carrier admin user'
        )
        parser.add_argument(
            '--admin-email',
            type=str,
            help='Email for carrier admin user'
        )
        parser.add_argument(
            '--admin-password',
            type=str,
            help='Password for carrier admin user'
        )
        parser.add_argument(
            '--employee-id',
            type=str,
            help='Employee ID for carrier admin'
        )
    
    def handle(self, *args, **options):
        name = options['name']
        legal_name = options['legal_name']
        naic_code = options['naic_code']
        fsca_license = options['fsca_license']
        license_category = options['license_category']
        address = options['address']
        city = options['city']
        province = options['province']
        postal_code = options['postal_code']
        phone = options['phone']
        email = options['email']
        authorized_capital = options['authorized_capital']
        
        admin_username = options.get('admin_username')
        admin_email = options.get('admin_email')
        admin_password = options.get('admin_password')
        employee_id = options.get('employee_id')
        
        try:
            with transaction.atomic():
                # Check if carrier already exists
                if Carrier.objects.filter(name=name).exists():
                    raise CommandError(f'Carrier with name "{name}" already exists')
                
                if Carrier.objects.filter(naic_code=naic_code).exists():
                    raise CommandError(f'Carrier with NAIC code "{naic_code}" already exists')
                
                if Carrier.objects.filter(fsca_license_number=fsca_license).exists():
                    raise CommandError(f'Carrier with FSCA license "{fsca_license}" already exists')
                
                # Create carrier
                carrier = Carrier.objects.create(
                    name=name,
                    legal_name=legal_name,
                    naic_code=naic_code,
                    fsca_license_number=fsca_license,
                    license_category=license_category,
                    address_line1=address,
                    city=city,
                    province=province,
                    postal_code=postal_code,
                    country='ZA',
                    phone=phone,
                    email=email,
                    authorized_capital=authorized_capital,
                    products_offered=['Funeral Insurance', 'Life Insurance'],
                    territories_covered=['South Africa'],
                    is_active=True,
                    enable_cross_tenant_access=True
                )
                
                self.stdout.write(
                    self.style.SUCCESS(f'Successfully created carrier "{name}"')
                )
                
                # Create admin user if provided
                if admin_username and admin_email and admin_password and employee_id:
                    # Check if user exists
                    try:
                        admin_user = User.objects.get(username=admin_username)
                        self.stdout.write(f'Using existing user: {admin_username}')
                    except User.DoesNotExist:
                        admin_user = User.objects.create_user(
                            username=admin_username,
                            email=admin_email,
                            password=admin_password,
                            is_staff=True
                        )
                        self.stdout.write(f'Created new carrier admin user: {admin_username}')
                    
                    # Create carrier user profile
                    carrier_user = CarrierUser.objects.create(
                        user=admin_user,
                        carrier=carrier,
                        role=CarrierUser.EXECUTIVE,
                        employee_id=employee_id,
                        department='Executive',
                        can_set_premiums=True,
                        can_approve_policies=True,
                        can_handle_claims=True,
                        can_manage_intermediaries=True,
                        can_view_financials=True,
                        can_access_all_tenants=True,
                        hired_date=date.today(),
                        is_active=True
                    )
                    
                    self.stdout.write(
                        self.style.SUCCESS(
                            f'Created carrier admin profile for {admin_user.username}'
                        )
                    )
                
                # Print carrier information
                self.stdout.write('\nCarrier Information:')
                self.stdout.write(f'  Name: {carrier.name}')
                self.stdout.write(f'  Legal Name: {carrier.legal_name}')
                self.stdout.write(f'  NAIC Code: {carrier.naic_code}')
                self.stdout.write(f'  FSCA License: {carrier.fsca_license_number}')
                self.stdout.write(f'  License Category: {carrier.license_category}')
                self.stdout.write(f'  Location: {carrier.city}, {carrier.province}')
                self.stdout.write(f'  Authorized Capital: R{carrier.authorized_capital:,.2f}')
                self.stdout.write(f'  Cross-tenant Access: {carrier.enable_cross_tenant_access}')
                
                if admin_username:
                    self.stdout.write(f'  Admin User: {admin_username}')
                    self.stdout.write(f'  Employee ID: {employee_id}')
        
        except Exception as e:
            raise CommandError(f'Error creating carrier: {str(e)}')