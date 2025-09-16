"""
ACORD-Compliant Funeral Insurance Models
Based on ACORD Life & Annuity Standards for Final Expense Insurance
"""

from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator, RegexValidator
from django.core.exceptions import ValidationError
from decimal import Decimal
import uuid
from datetime import datetime, timedelta
from django.utils import timezone


class FuneralPolicyType(models.Model):
    """Funeral/Final Expense Insurance Product Types"""
    
    UNDERWRITING_TYPES = [
        ('simplified', 'Simplified Underwriting'),
        ('guaranteed', 'Guaranteed Acceptance'),
        ('traditional', 'Traditional Underwriting'),
    ]
    
    BENEFIT_TYPES = [
        ('level', 'Level Death Benefit'),
        ('graded', 'Graded Death Benefit'),
        ('modified', 'Modified Death Benefit'),
    ]
    
    # ACORD Product Identification
    acord_product_code = models.CharField(
        max_length=20, 
        default='LIFE-FE',
        help_text='ACORD Product Code for Final Expense'
    )
    product_name = models.CharField(max_length=100)
    product_description = models.TextField()
    
    # Underwriting Configuration
    underwriting_type = models.CharField(
        max_length=20, 
        choices=UNDERWRITING_TYPES,
        default='simplified'
    )
    benefit_type = models.CharField(
        max_length=20,
        choices=BENEFIT_TYPES,
        default='level'
    )
    
    # Age Limits (ACORD compliant)
    minimum_issue_age = models.IntegerField(default=0)
    maximum_issue_age = models.IntegerField(default=85)
    
    # Coverage Limits (ACORD compliant)
    minimum_coverage = models.DecimalField(
        max_digits=12, 
        decimal_places=2, 
        default=5000,
        validators=[MinValueValidator(Decimal('5000'))]
    )
    maximum_coverage = models.DecimalField(
        max_digits=12, 
        decimal_places=2, 
        default=50000,
        validators=[MaxValueValidator(Decimal('50000'))]
    )
    coverage_increment = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        default=1000
    )
    
    # Graded Benefit Configuration (for guaranteed acceptance)
    graded_year1_percentage = models.DecimalField(
        max_digits=5, 
        decimal_places=2, 
        default=0,  # Return of premium
        help_text='Percentage of death benefit paid in year 1'
    )
    graded_year2_percentage = models.DecimalField(
        max_digits=5, 
        decimal_places=2, 
        default=50,
        help_text='Percentage of death benefit paid in year 2'
    )
    graded_year3_percentage = models.DecimalField(
        max_digits=5, 
        decimal_places=2, 
        default=100,
        help_text='Full death benefit from year 3'
    )
    
    # Premium Factors
    base_premium_rate = models.DecimalField(
        max_digits=8, 
        decimal_places=6, 
        default=0.0500
    )
    
    # State Availability
    available_states = models.JSONField(
        default=list,
        help_text='List of state codes where product is available'
    )
    
    # Metadata
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Funeral Policy Type"
        verbose_name_plural = "Funeral Policy Types"
    
    def __str__(self):
        return f"{self.product_name} ({self.underwriting_type})"


class FuneralPolicyHolder(models.Model):
    """ACORD-Compliant Policy Holder/Insured Information"""
    
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('U', 'Unknown'),  # ACORD allows Unknown
    ]
    
    MARITAL_STATUS_CHOICES = [
        ('S', 'Single'),
        ('M', 'Married'),
        ('D', 'Divorced'),
        ('W', 'Widowed'),
        ('P', 'Domestic Partner'),
    ]
    
    CONTACT_PREFERENCE_CHOICES = [
        ('phone', 'Phone'),
        ('email', 'Email'),
        ('mail', 'Mail'),
        ('sms', 'SMS'),
    ]
    
    # Link to Django User
    user = models.OneToOneField(
        User, 
        on_delete=models.CASCADE, 
        related_name='funeral_profile'
    )
    
    # ACORD Personal Identification
    first_name = models.CharField(max_length=50)
    middle_name = models.CharField(max_length=50, blank=True)
    last_name = models.CharField(max_length=50)
    suffix = models.CharField(max_length=10, blank=True)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    marital_status = models.CharField(max_length=1, choices=MARITAL_STATUS_CHOICES)
    
    # ACORD Identification Numbers
    ssn_tax_id = models.CharField(
        max_length=11,
        validators=[RegexValidator(r'^\d{3}-\d{2}-\d{4}$|^\d{9}$')],
        help_text='SSN in format XXX-XX-XXXX or XXXXXXXXX'
    )
    drivers_license_number = models.CharField(max_length=50, blank=True)
    drivers_license_state = models.CharField(max_length=2, blank=True)
    
    # ACORD Contact Information
    primary_phone = models.CharField(
        max_length=20,
        validators=[RegexValidator(r'^\+?1?\d{9,15}$')]
    )
    secondary_phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField()
    preferred_contact_method = models.CharField(
        max_length=10, 
        choices=CONTACT_PREFERENCE_CHOICES,
        default='phone'
    )
    
    # ACORD Address Information
    address_line1 = models.CharField(max_length=100)
    address_line2 = models.CharField(max_length=100, blank=True)
    city = models.CharField(max_length=50)
    state_province = models.CharField(max_length=50)
    postal_code = models.CharField(max_length=15)
    country = models.CharField(max_length=2, default='US')  # ISO 3166-1 alpha-2
    
    # Mailing Address (if different)
    mail_address_line1 = models.CharField(max_length=100, blank=True)
    mail_address_line2 = models.CharField(max_length=100, blank=True)
    mail_city = models.CharField(max_length=50, blank=True)
    mail_state_province = models.CharField(max_length=50, blank=True)
    mail_postal_code = models.CharField(max_length=15, blank=True)
    mail_country = models.CharField(max_length=2, blank=True)
    
    # Additional Information
    occupation = models.CharField(max_length=100, blank=True)
    annual_income = models.DecimalField(
        max_digits=12, 
        decimal_places=2, 
        null=True, 
        blank=True
    )
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Funeral Policy Holder"
        verbose_name_plural = "Funeral Policy Holders"
    
    @property
    def age(self):
        """Calculate current age"""
        today = timezone.now().date()
        return today.year - self.date_of_birth.year - (
            (today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day)
        )
    
    @property
    def full_name(self):
        """Return full name formatted per ACORD standards"""
        parts = [self.first_name]
        if self.middle_name:
            parts.append(self.middle_name)
        parts.append(self.last_name)
        if self.suffix:
            parts.append(self.suffix)
        return ' '.join(parts)
    
    def __str__(self):
        return f"{self.full_name} ({self.ssn_tax_id[-4:]})"


class SimplifiedHealthQuestionnaire(models.Model):
    """ACORD-Compliant Simplified Health Questions for Funeral Insurance"""
    
    TOBACCO_TYPE_CHOICES = [
        ('cigarettes', 'Cigarettes'),
        ('cigars', 'Cigars'),
        ('pipe', 'Pipe'),
        ('chewing', 'Chewing Tobacco'),
        ('vaping', 'Vaping/E-Cigarettes'),
    ]
    
    policy_holder = models.OneToOneField(
        FuneralPolicyHolder,
        on_delete=models.CASCADE,
        related_name='health_questionnaire'
    )
    
    # Physical Measurements
    height_inches = models.IntegerField(validators=[MinValueValidator(36), MaxValueValidator(96)])
    weight_pounds = models.IntegerField(validators=[MinValueValidator(50), MaxValueValidator(600)])
    
    # Tobacco Use (ACORD standard)
    tobacco_use = models.BooleanField(default=False)
    tobacco_type = models.CharField(
        max_length=20, 
        choices=TOBACCO_TYPE_CHOICES, 
        blank=True
    )
    tobacco_last_use = models.DateField(null=True, blank=True)
    
    # Simplified Health Questions (ACORD compliant)
    hospitalized_2years = models.BooleanField(
        default=False,
        help_text='Hospitalized in past 2 years?'
    )
    terminal_illness = models.BooleanField(
        default=False,
        help_text='Currently have terminal illness?'
    )
    aids_hiv = models.BooleanField(
        default=False,
        help_text='Diagnosed with AIDS or HIV?'
    )
    organ_transplant = models.BooleanField(
        default=False,
        help_text='Awaiting organ transplant?'
    )
    dialysis = models.BooleanField(
        default=False,
        help_text='Currently on dialysis?'
    )
    cancer_5years = models.BooleanField(
        default=False,
        help_text='Cancer treatment in past 5 years?'
    )
    heart_condition = models.BooleanField(
        default=False,
        help_text='Heart disease or stroke?'
    )
    diabetes_insulin = models.BooleanField(
        default=False,
        help_text='Diabetes requiring insulin?'
    )
    copd = models.BooleanField(
        default=False,
        help_text='Chronic lung disease?'
    )
    liver_disease = models.BooleanField(
        default=False,
        help_text='Cirrhosis or chronic liver disease?'
    )
    
    # Additional Details (if needed)
    health_details = models.TextField(blank=True)
    
    # Metadata
    completed_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Health Questionnaire"
        verbose_name_plural = "Health Questionnaires"
    
    @property
    def bmi(self):
        """Calculate BMI"""
        if self.height_inches and self.weight_pounds:
            return (self.weight_pounds * 703) / (self.height_inches ** 2)
        return None
    
    @property
    def is_eligible_simplified(self):
        """Check if eligible for simplified underwriting"""
        knockout_conditions = [
            self.terminal_illness,
            self.aids_hiv,
            self.organ_transplant,
            self.dialysis,
        ]
        return not any(knockout_conditions)
    
    def __str__(self):
        return f"Health Questionnaire for {self.policy_holder.full_name}"


class FuneralPolicy(models.Model):
    """ACORD-Compliant Funeral Insurance Policy"""
    
    APPLICATION_STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('underwriting_review', 'Underwriting Review'),
        ('pending_requirements', 'Pending Requirements'),
        ('approved', 'Approved'),
        ('issued', 'Issued'),
        ('delivered', 'Delivered'),
        ('in_force', 'In Force'),
        ('declined', 'Declined'),
        ('withdrawn', 'Withdrawn'),
        ('not_taken', 'Not Taken'),
    ]
    
    POLICY_STATUS_CHOICES = [
        ('active', 'Active'),
        ('grace', 'Grace Period'),
        ('lapsed', 'Lapsed'),
        ('reinstated', 'Reinstated'),
        ('reduced', 'Reduced Paid-Up'),
        ('matured', 'Matured'),
        ('surrendered', 'Surrendered'),
        ('death_claim', 'Death Claim'),
        ('terminated', 'Terminated'),
    ]
    
    PAYMENT_FREQUENCY_CHOICES = [
        ('monthly', 'Monthly'),
        ('quarterly', 'Quarterly'),
        ('semi_annual', 'Semi-Annual'),
        ('annual', 'Annual'),
    ]
    
    # ACORD Policy Identification
    policy_number = models.CharField(
        max_length=30, 
        unique=True, 
        blank=True
    )
    application_number = models.CharField(
        max_length=30, 
        unique=True, 
        blank=True
    )
    
    # Relationships
    policy_holder = models.ForeignKey(
        FuneralPolicyHolder, 
        on_delete=models.CASCADE,
        related_name='funeral_policies'
    )
    policy_type = models.ForeignKey(
        FuneralPolicyType, 
        on_delete=models.PROTECT
    )
    
    # ACORD Coverage Information
    coverage_amount = models.DecimalField(
        max_digits=12, 
        decimal_places=2,
        validators=[
            MinValueValidator(Decimal('5000')),
            MaxValueValidator(Decimal('50000'))
        ]
    )
    premium_amount = models.DecimalField(
        max_digits=10, 
        decimal_places=2
    )
    payment_frequency = models.CharField(
        max_length=20, 
        choices=PAYMENT_FREQUENCY_CHOICES,
        default='monthly'
    )
    
    # ACORD Policy Dates
    application_date = models.DateField()
    effective_date = models.DateField()
    issue_date = models.DateField(null=True, blank=True)
    delivery_date = models.DateField(null=True, blank=True)
    
    # Status Fields
    application_status = models.CharField(
        max_length=30,
        choices=APPLICATION_STATUS_CHOICES,
        default='draft'
    )
    policy_status = models.CharField(
        max_length=20,
        choices=POLICY_STATUS_CHOICES,
        default='active'
    )
    
    # Underwriting Information
    underwriting_class = models.CharField(
        max_length=50, 
        blank=True,
        help_text='Standard, Preferred, Substandard, etc.'
    )
    underwriting_decision = models.CharField(
        max_length=50, 
        blank=True
    )
    underwriting_notes = models.TextField(blank=True)
    
    # Rider Options
    accidental_death_benefit = models.BooleanField(default=False)
    accidental_death_amount = models.DecimalField(
        max_digits=12, 
        decimal_places=2,
        null=True, 
        blank=True
    )
    child_rider = models.BooleanField(default=False)
    child_rider_amount = models.DecimalField(
        max_digits=12, 
        decimal_places=2,
        null=True, 
        blank=True
    )
    
    # Free Look Period
    free_look_end_date = models.DateField(null=True, blank=True)
    
    # Agent/Producer Information
    producer_code = models.CharField(max_length=50)
    producer_name = models.CharField(max_length=100)
    producer_npn = models.CharField(
        max_length=10,
        help_text='National Producer Number'
    )
    writing_agent_code = models.CharField(max_length=50, blank=True)
    servicing_agent_code = models.CharField(max_length=50, blank=True)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL, 
        null=True,
        related_name='created_funeral_policies'
    )
    
    class Meta:
        verbose_name = "Funeral Policy"
        verbose_name_plural = "Funeral Policies"
        ordering = ['-created_at']
    
    def save(self, *args, **kwargs):
        if not self.policy_number:
            self.policy_number = self.generate_policy_number()
        if not self.application_number:
            self.application_number = self.generate_application_number()
        if not self.premium_amount:
            self.calculate_premium()
        if self.delivery_date and not self.free_look_end_date:
            self.free_look_end_date = self.delivery_date + timedelta(days=30)
        super().save(*args, **kwargs)
    
    def generate_policy_number(self):
        """Generate ACORD-compliant policy number"""
        prefix = "FE"  # Final Expense
        year = timezone.now().year
        count = FuneralPolicy.objects.count() + 1
        return f"{prefix}{year}{count:08d}"
    
    def generate_application_number(self):
        """Generate ACORD-compliant application number"""
        prefix = "APP"
        timestamp = timezone.now().strftime("%Y%m%d%H%M%S")
        return f"{prefix}{timestamp}"
    
    def calculate_premium(self):
        """Calculate premium based on ACORD factors"""
        base_rate = self.policy_type.base_premium_rate
        coverage = self.coverage_amount
        
        # Age factor
        age = self.policy_holder.age
        age_factor = Decimal('1') + (Decimal(max(0, age - 50)) * Decimal('0.03'))
        
        # Gender factor
        gender_factor = Decimal('1.0') if self.policy_holder.gender == 'F' else Decimal('1.1')
        
        # Tobacco factor
        tobacco_factor = Decimal('1.0')
        if hasattr(self.policy_holder, 'health_questionnaire'):
            if self.policy_holder.health_questionnaire.tobacco_use:
                tobacco_factor = Decimal('1.5')
        
        # Calculate annual premium
        annual_premium = coverage * base_rate * age_factor * gender_factor * tobacco_factor / Decimal('1000')
        
        # Apply payment frequency
        frequency_factors = {
            'monthly': Decimal('12'),
            'quarterly': Decimal('4'),
            'semi_annual': Decimal('2'),
            'annual': Decimal('1'),
        }
        
        divisor = frequency_factors.get(self.payment_frequency, Decimal('12'))
        self.premium_amount = (annual_premium / divisor).quantize(Decimal('0.01'))
        
        return self.premium_amount
    
    @property
    def is_in_free_look(self):
        """Check if policy is in free look period"""
        if self.free_look_end_date:
            return timezone.now().date() <= self.free_look_end_date
        return False
    
    @property
    def effective_death_benefit(self):
        """Calculate effective death benefit based on policy type and duration"""
        if self.policy_type.benefit_type == 'level':
            return self.coverage_amount
        elif self.policy_type.benefit_type == 'graded':
            # Calculate based on policy duration
            if not self.effective_date:
                return Decimal('0')
            
            years_active = (timezone.now().date() - self.effective_date).days / 365.25
            
            if years_active < 1:
                # Year 1: Return of premiums
                return self.premium_amount * Decimal('12') if self.payment_frequency == 'monthly' else self.premium_amount
            elif years_active < 2:
                # Year 2: Percentage of death benefit
                return self.coverage_amount * (self.policy_type.graded_year2_percentage / Decimal('100'))
            else:
                # Year 3+: Full death benefit
                return self.coverage_amount
        
        return self.coverage_amount
    
    def __str__(self):
        return f"{self.policy_number} - {self.policy_holder.full_name}"


class FuneralPolicyBeneficiary(models.Model):
    """ACORD-Compliant Beneficiary Designation"""
    
    BENEFICIARY_TYPE_CHOICES = [
        ('person', 'Person'),
        ('trust', 'Trust'),
        ('estate', 'Estate'),
        ('charity', 'Charity'),
    ]
    
    RELATIONSHIP_CHOICES = [
        ('spouse', 'Spouse'),
        ('child', 'Child'),
        ('parent', 'Parent'),
        ('sibling', 'Sibling'),
        ('grandchild', 'Grandchild'),
        ('friend', 'Friend'),
        ('other', 'Other'),
    ]
    
    BENEFICIARY_CLASS_CHOICES = [
        ('primary', 'Primary'),
        ('contingent', 'Contingent'),
    ]
    
    policy = models.ForeignKey(
        FuneralPolicy,
        on_delete=models.CASCADE,
        related_name='beneficiaries'
    )
    
    # ACORD Beneficiary Information
    beneficiary_class = models.CharField(
        max_length=20,
        choices=BENEFICIARY_CLASS_CHOICES,
        default='primary'
    )
    beneficiary_type = models.CharField(
        max_length=20,
        choices=BENEFICIARY_TYPE_CHOICES,
        default='person'
    )
    
    # Person Information (if beneficiary_type is 'person')
    first_name = models.CharField(max_length=50, blank=True)
    middle_name = models.CharField(max_length=50, blank=True)
    last_name = models.CharField(max_length=50, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    ssn = models.CharField(
        max_length=11, 
        blank=True,
        validators=[RegexValidator(r'^\d{3}-\d{2}-\d{4}$|^\d{9}$')]
    )
    
    # Entity Information (if not person)
    entity_name = models.CharField(max_length=100, blank=True)
    tax_id = models.CharField(max_length=20, blank=True)
    
    # Common Fields
    relationship = models.CharField(
        max_length=20,
        choices=RELATIONSHIP_CHOICES
    )
    share_percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        validators=[
            MinValueValidator(Decimal('0.01')),
            MaxValueValidator(Decimal('100.00'))
        ]
    )
    
    # ACORD Address Information
    address_line1 = models.CharField(max_length=100)
    address_line2 = models.CharField(max_length=100, blank=True)
    city = models.CharField(max_length=50)
    state_province = models.CharField(max_length=50)
    postal_code = models.CharField(max_length=15)
    country = models.CharField(max_length=2, default='US')
    
    # Contact Information
    phone_number = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Policy Beneficiary"
        verbose_name_plural = "Policy Beneficiaries"
        ordering = ['beneficiary_class', '-share_percentage']
    
    def clean(self):
        """Validate beneficiary data"""
        if self.beneficiary_type == 'person' and not all([self.first_name, self.last_name]):
            raise ValidationError('First name and last name are required for person beneficiaries')
        if self.beneficiary_type != 'person' and not self.entity_name:
            raise ValidationError('Entity name is required for non-person beneficiaries')
    
    @property
    def full_name(self):
        """Return full name or entity name"""
        if self.beneficiary_type == 'person':
            parts = [self.first_name]
            if self.middle_name:
                parts.append(self.middle_name)
            parts.append(self.last_name)
            return ' '.join(parts)
        return self.entity_name
    
    @property
    def benefit_amount(self):
        """Calculate benefit amount based on percentage"""
        return self.policy.effective_death_benefit * (self.share_percentage / Decimal('100'))
    
    def __str__(self):
        return f"{self.full_name} ({self.share_percentage}% {self.beneficiary_class})"


class PaymentAuthorization(models.Model):
    """ACORD-Compliant Payment Authorization"""
    
    PAYMENT_METHOD_CHOICES = [
        ('ach', 'ACH/Bank Draft'),
        ('credit', 'Credit Card'),
        ('debit', 'Debit Card'),
        ('check', 'Check'),
    ]
    
    ACCOUNT_TYPE_CHOICES = [
        ('checking', 'Checking'),
        ('savings', 'Savings'),
    ]
    
    policy = models.OneToOneField(
        FuneralPolicy,
        on_delete=models.CASCADE,
        related_name='payment_authorization'
    )
    
    # Payment Method
    payment_method = models.CharField(
        max_length=10,
        choices=PAYMENT_METHOD_CHOICES
    )
    
    # ACH Information
    account_type = models.CharField(
        max_length=10,
        choices=ACCOUNT_TYPE_CHOICES,
        blank=True
    )
    routing_number = models.CharField(
        max_length=9,
        blank=True,
        validators=[RegexValidator(r'^\d{9}$')]
    )
    account_number_encrypted = models.CharField(max_length=255, blank=True)
    account_holder_name = models.CharField(max_length=100, blank=True)
    
    # Card Information (encrypted)
    card_number_encrypted = models.CharField(max_length=255, blank=True)
    card_expiration = models.CharField(max_length=5, blank=True)  # MM/YY
    card_cvv_encrypted = models.CharField(max_length=255, blank=True)
    card_holder_name = models.CharField(max_length=100, blank=True)
    
    # Billing Information
    billing_day = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(28)]
    )
    initial_payment_amount = models.DecimalField(max_digits=10, decimal_places=2)
    recurring_payment_amount = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Authorization
    authorization_date = models.DateTimeField()
    authorization_signature = models.TextField()  # Electronic signature data
    authorization_ip = models.GenericIPAddressField()
    
    # Status
    active = models.BooleanField(default=True)
    last_payment_date = models.DateField(null=True, blank=True)
    next_payment_date = models.DateField()
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Payment Authorization"
        verbose_name_plural = "Payment Authorizations"
    
    def __str__(self):
        return f"Payment Auth for {self.policy.policy_number}"