"""
South African Compliant Funeral Insurance Models
Based on ACORD standards + SA regulatory requirements (FSCA, FICA, POPI)
"""

from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator, RegexValidator
from django.core.exceptions import ValidationError
from decimal import Decimal
import uuid
import re
from datetime import datetime, timedelta
from django.utils import timezone


def validate_sa_id_number(value):
    """Validate South African ID number format and check digit"""
    if not value or len(value) != 13 or not value.isdigit():
        raise ValidationError('SA ID number must be 13 digits')
    
    # Validate date part (first 6 digits)
    year = int(value[:2])
    month = int(value[2:4])
    day = int(value[4:6])
    
    if month < 1 or month > 12:
        raise ValidationError('Invalid month in SA ID number')
    if day < 1 or day > 31:
        raise ValidationError('Invalid day in SA ID number')
    
    # Calculate check digit (Luhn algorithm)
    digits = [int(d) for d in value[:-1]]
    total = 0
    
    for i, digit in enumerate(digits):
        if i % 2 == 0:  # Even positions (0-indexed)
            total += digit
        else:  # Odd positions - multiply by 2 and add digits
            doubled = digit * 2
            total += doubled // 10 + doubled % 10
    
    check_digit = (10 - (total % 10)) % 10
    if int(value[-1]) != check_digit:
        raise ValidationError('Invalid SA ID number - check digit error')


class SAFuneralPolicyType(models.Model):
    """South African Funeral Insurance Product Types"""
    
    UNDERWRITING_TYPES = [
        ('simplified', 'Simplified Underwriting'),
        ('guaranteed', 'Guaranteed Acceptance'),
        ('full', 'Full Underwriting'),
    ]
    
    BENEFIT_TYPES = [
        ('level', 'Level Death Benefit'),
        ('graded', 'Graded Death Benefit (6-month waiting period)'),
        ('immediate', 'Immediate Death Benefit'),
    ]
    
    # ACORD + SA Product Identification
    product_code = models.CharField(
        max_length=20, 
        unique=True,
        help_text='Internal product code (e.g., FUN-BASIC-001)'
    )
    product_name = models.CharField(max_length=100)
    product_description = models.TextField()
    
    # FSCA Compliance
    fsca_approved = models.BooleanField(
        default=False,
        help_text='Product approved by FSCA'
    )
    fsca_reference = models.CharField(max_length=50, blank=True)
    
    # Underwriting Configuration
    underwriting_type = models.CharField(
        max_length=20, 
        choices=UNDERWRITING_TYPES,
        default='simplified'
    )
    benefit_type = models.CharField(
        max_length=20,
        choices=BENEFIT_TYPES,
        default='graded'
    )
    
    # SA Specific Age Limits
    minimum_issue_age = models.IntegerField(default=18)
    maximum_issue_age = models.IntegerField(default=75)
    
    # SA Coverage Limits (in ZAR)
    minimum_coverage = models.DecimalField(
        max_digits=12, 
        decimal_places=2, 
        default=5000,
        help_text='Minimum coverage in ZAR'
    )
    maximum_coverage = models.DecimalField(
        max_digits=12, 
        decimal_places=2, 
        default=100000,
        help_text='Maximum coverage in ZAR'
    )
    coverage_increment = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        default=1000
    )
    
    # Waiting Period (SA funeral insurance standard)
    natural_death_waiting_months = models.IntegerField(
        default=6,
        help_text='Waiting period for natural death (months)'
    )
    accidental_death_waiting_months = models.IntegerField(
        default=0,
        help_text='Waiting period for accidental death (months)'
    )
    suicide_exclusion_months = models.IntegerField(
        default=24,
        help_text='Suicide exclusion period (months)'
    )
    
    # Premium Configuration
    base_monthly_rate_per_thousand = models.DecimalField(
        max_digits=8, 
        decimal_places=4, 
        default=5.00,
        help_text='Base monthly premium per R1000 coverage'
    )
    
    # SA Provinces where available
    SA_PROVINCES = [
        ('EC', 'Eastern Cape'),
        ('FS', 'Free State'),
        ('GP', 'Gauteng'),
        ('KZN', 'KwaZulu-Natal'),
        ('LP', 'Limpopo'),
        ('MP', 'Mpumalanga'),
        ('NC', 'Northern Cape'),
        ('NW', 'North West'),
        ('WC', 'Western Cape'),
    ]
    
    available_provinces = models.JSONField(
        default=list,
        help_text='List of SA province codes where product is available'
    )
    
    # TCF Compliance
    tcf_assessment_date = models.DateField(
        null=True, 
        blank=True,
        help_text='Last TCF (Treating Customers Fairly) assessment date'
    )
    tcf_compliant = models.BooleanField(default=False)
    
    # Metadata
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "SA Funeral Policy Type"
        verbose_name_plural = "SA Funeral Policy Types"
    
    def __str__(self):
        return f"{self.product_name} ({self.product_code})"


class SAFuneralPolicyHolder(models.Model):
    """FICA & POPI Compliant Policy Holder Information"""
    
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]
    
    MARITAL_STATUS_CHOICES = [
        ('single', 'Single'),
        ('married', 'Married'),
        ('divorced', 'Divorced'),
        ('widowed', 'Widowed'),
        ('separated', 'Separated'),
        ('life_partner', 'Life Partner'),
    ]
    
    CONTACT_PREFERENCE_CHOICES = [
        ('sms', 'SMS'),
        ('call', 'Phone Call'),
        ('email', 'Email'),
        ('whatsapp', 'WhatsApp'),
        ('post', 'Postal Mail'),
    ]
    
    LANGUAGE_CHOICES = [
        ('en', 'English'),
        ('af', 'Afrikaans'),
        ('zu', 'isiZulu'),
        ('xh', 'isiXhosa'),
        ('st', 'Sesotho'),
        ('tn', 'Setswana'),
        ('ss', 'siSwati'),
        ('ve', 'Tshivenda'),
        ('ts', 'Xitsonga'),
        ('nd', 'isiNdebele'),
        ('nso', 'Sepedi'),
    ]
    
    SA_PROVINCES = [
        ('EC', 'Eastern Cape'),
        ('FS', 'Free State'),
        ('GP', 'Gauteng'),
        ('KZN', 'KwaZulu-Natal'),
        ('LP', 'Limpopo'),
        ('MP', 'Mpumalanga'),
        ('NC', 'Northern Cape'),
        ('NW', 'North West'),
        ('WC', 'Western Cape'),
    ]
    
    # Link to Django User
    user = models.OneToOneField(
        User, 
        on_delete=models.CASCADE, 
        related_name='sa_funeral_profile'
    )
    
    # FICA Required Personal Information
    first_name = models.CharField(max_length=50)
    middle_name = models.CharField(max_length=50, blank=True)
    last_name = models.CharField(max_length=50)
    maiden_name = models.CharField(
        max_length=50, 
        blank=True,
        help_text='Maiden name (if applicable)'
    )
    
    # SA ID Number (FICA requirement)
    sa_id_number = models.CharField(
        max_length=13,
        unique=True,
        validators=[validate_sa_id_number],
        help_text='13-digit South African ID number'
    )
    
    # Date of birth (extracted from ID but verified)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    marital_status = models.CharField(max_length=20, choices=MARITAL_STATUS_CHOICES)
    
    # SA Citizenship/Residency Status
    citizenship_status = models.CharField(
        max_length=20,
        choices=[
            ('citizen', 'SA Citizen'),
            ('permanent_resident', 'Permanent Resident'),
            ('work_permit', 'Work Permit Holder'),
            ('other', 'Other'),
        ],
        default='citizen'
    )
    
    # Contact Information (FICA compliant)
    primary_mobile = models.CharField(
        max_length=15,
        validators=[RegexValidator(r'^(\+27|0)[6-8][0-9]{8}$')],
        help_text='SA mobile number format: +27821234567 or 0821234567'
    )
    secondary_mobile = models.CharField(
        max_length=15, 
        blank=True,
        validators=[RegexValidator(r'^(\+27|0)[6-8][0-9]{8}$')]
    )
    landline = models.CharField(
        max_length=15, 
        blank=True,
        validators=[RegexValidator(r'^(\+27|0)[1-5][0-9]{8}$')]
    )
    email = models.EmailField()
    
    # Communication Preferences (POPI compliance)
    preferred_language = models.CharField(
        max_length=5, 
        choices=LANGUAGE_CHOICES,
        default='en'
    )
    preferred_contact_method = models.CharField(
        max_length=20, 
        choices=CONTACT_PREFERENCE_CHOICES,
        default='sms'
    )
    marketing_consent = models.BooleanField(
        default=False,
        help_text='Consent to receive marketing communications'
    )
    
    # FICA Compliant Address Information
    physical_address_line1 = models.CharField(
        max_length=100,
        help_text='Street address or stand number'
    )
    physical_address_line2 = models.CharField(max_length=100, blank=True)
    physical_suburb = models.CharField(max_length=100)
    physical_city = models.CharField(max_length=100)
    physical_province = models.CharField(
        max_length=3, 
        choices=SA_PROVINCES
    )
    physical_postal_code = models.CharField(
        max_length=4,
        validators=[RegexValidator(r'^\d{4}$')]
    )
    
    # Postal Address (if different)
    postal_different = models.BooleanField(
        default=False,
        help_text='Is postal address different from physical address?'
    )
    postal_address_line1 = models.CharField(max_length=100, blank=True)
    postal_address_line2 = models.CharField(max_length=100, blank=True)
    postal_suburb = models.CharField(max_length=100, blank=True)
    postal_city = models.CharField(max_length=100, blank=True)
    postal_province = models.CharField(
        max_length=3, 
        choices=SA_PROVINCES,
        blank=True
    )
    postal_postal_code = models.CharField(
        max_length=4,
        blank=True,
        validators=[RegexValidator(r'^\d{4}$')]
    )
    
    # Employment Information (FICA)
    occupation = models.CharField(max_length=100)
    employer_name = models.CharField(max_length=100, blank=True)
    monthly_income = models.DecimalField(
        max_digits=12, 
        decimal_places=2, 
        null=True, 
        blank=True,
        help_text='Monthly income in ZAR'
    )
    
    # Next of Kin (Emergency Contact)
    next_of_kin_name = models.CharField(max_length=100)
    next_of_kin_relationship = models.CharField(max_length=50)
    next_of_kin_mobile = models.CharField(
        max_length=15,
        validators=[RegexValidator(r'^(\+27|0)[6-8][0-9]{8}$')]
    )
    
    # FICA Risk Assessment
    politically_exposed_person = models.BooleanField(
        default=False,
        help_text='Are you a Politically Exposed Person (PEP)?'
    )
    high_risk_country_exposure = models.BooleanField(
        default=False,
        help_text='Do you have ties to high-risk countries?'
    )
    
    # POPI Compliance
    popi_consent_date = models.DateTimeField(
        null=True, 
        blank=True,
        help_text='Date POPI consent was given'
    )
    popi_consent_version = models.CharField(
        max_length=10, 
        blank=True,
        help_text='Version of privacy policy consented to'
    )
    
    # FICA Documentation Status
    fica_compliant = models.BooleanField(
        default=False,
        help_text='All FICA documents verified'
    )
    fica_verification_date = models.DateTimeField(null=True, blank=True)
    fica_review_due_date = models.DateField(
        null=True, 
        blank=True,
        help_text='Next FICA review due date (max 5 years)'
    )
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "SA Funeral Policy Holder"
        verbose_name_plural = "SA Funeral Policy Holders"
    
    def save(self, *args, **kwargs):
        # Extract info from SA ID number
        if self.sa_id_number and len(self.sa_id_number) == 13:
            # Extract date of birth
            year = int(self.sa_id_number[:2])
            current_year = timezone.now().year % 100
            if year <= current_year:
                year += 2000
            else:
                year += 1900
            
            month = int(self.sa_id_number[2:4])
            day = int(self.sa_id_number[4:6])
            
            try:
                self.date_of_birth = datetime(year, month, day).date()
            except ValueError:
                pass  # Invalid date, let validation handle it
            
            # Extract gender
            gender_digit = int(self.sa_id_number[6:10])
            self.gender = 'M' if gender_digit >= 5000 else 'F'
        
        # Set FICA review due date (5 years from verification)
        if self.fica_verification_date and not self.fica_review_due_date:
            self.fica_review_due_date = (
                self.fica_verification_date.date() + timedelta(days=365*5)
            )
        
        super().save(*args, **kwargs)
    
    @property
    def age(self):
        """Calculate current age"""
        today = timezone.now().date()
        return today.year - self.date_of_birth.year - (
            (today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day)
        )
    
    @property
    def full_name(self):
        """Return full name"""
        parts = [self.first_name]
        if self.middle_name:
            parts.append(self.middle_name)
        parts.append(self.last_name)
        return ' '.join(parts)
    
    @property
    def display_address(self):
        """Return formatted physical address"""
        parts = [self.physical_address_line1]
        if self.physical_address_line2:
            parts.append(self.physical_address_line2)
        parts.extend([
            self.physical_suburb,
            self.physical_city,
            f"{self.get_physical_province_display()} {self.physical_postal_code}"
        ])
        return ', '.join(parts)
    
    @property
    def is_fica_due_for_review(self):
        """Check if FICA review is due"""
        if not self.fica_review_due_date:
            return True
        return timezone.now().date() >= self.fica_review_due_date
    
    def __str__(self):
        return f"{self.full_name} ({self.sa_id_number})"


class SAHealthQuestionnaire(models.Model):
    """South African Funeral Insurance Health Questions"""
    
    TOBACCO_TYPE_CHOICES = [
        ('cigarettes', 'Cigarettes'),
        ('pipe', 'Pipe'),
        ('cigars', 'Cigars'),
        ('snuff', 'Snuff'),
        ('other', 'Other'),
    ]
    
    policy_holder = models.OneToOneField(
        SAFuneralPolicyHolder,
        on_delete=models.CASCADE,
        related_name='health_questionnaire'
    )
    
    # Physical Measurements
    height_cm = models.IntegerField(
        validators=[MinValueValidator(100), MaxValueValidator(250)],
        help_text='Height in centimeters'
    )
    weight_kg = models.IntegerField(
        validators=[MinValueValidator(30), MaxValueValidator(300)],
        help_text='Weight in kilograms'
    )
    
    # Tobacco Use
    tobacco_use = models.BooleanField(
        default=False,
        help_text='Do you use tobacco products?'
    )
    tobacco_type = models.CharField(
        max_length=20, 
        choices=TOBACCO_TYPE_CHOICES, 
        blank=True
    )
    tobacco_last_use = models.DateField(
        null=True, 
        blank=True,
        help_text='Date of last tobacco use'
    )
    
    # SA Simplified Health Questions
    hospitalized_12months = models.BooleanField(
        default=False,
        help_text='Have you been hospitalized in the past 12 months?'
    )
    chronic_medication = models.BooleanField(
        default=False,
        help_text='Are you currently taking chronic medication?'
    )
    terminal_illness = models.BooleanField(
        default=False,
        help_text='Do you have a terminal illness?'
    )
    aids_hiv = models.BooleanField(
        default=False,
        help_text='Have you been diagnosed with HIV/AIDS?'
    )
    cancer_5years = models.BooleanField(
        default=False,
        help_text='Have you had cancer in the past 5 years?'
    )
    heart_disease = models.BooleanField(
        default=False,
        help_text='Do you have heart disease?'
    )
    stroke = models.BooleanField(
        default=False,
        help_text='Have you had a stroke?'
    )
    diabetes = models.BooleanField(
        default=False,
        help_text='Do you have diabetes?'
    )
    kidney_disease = models.BooleanField(
        default=False,
        help_text='Do you have kidney disease?'
    )
    liver_disease = models.BooleanField(
        default=False,
        help_text='Do you have liver disease?'
    )
    
    # Additional health details
    health_details = models.TextField(
        blank=True,
        help_text='Additional health information (if applicable)'
    )
    
    # Declaration
    declaration_signed = models.BooleanField(
        default=False,
        help_text='Health declaration signed by applicant'
    )
    declaration_date = models.DateTimeField(null=True, blank=True)
    
    # Metadata
    completed_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "SA Health Questionnaire"
        verbose_name_plural = "SA Health Questionnaires"
    
    @property
    def bmi(self):
        """Calculate BMI"""
        if self.height_cm and self.weight_kg:
            height_m = self.height_cm / 100
            return round(self.weight_kg / (height_m ** 2), 1)
        return None
    
    @property
    def is_high_risk(self):
        """Determine if applicant is high risk"""
        high_risk_conditions = [
            self.terminal_illness,
            self.aids_hiv,
            self.cancer_5years,
            self.heart_disease,
            self.stroke,
        ]
        return any(high_risk_conditions)
    
    @property
    def underwriting_decision(self):
        """Suggest underwriting decision"""
        if self.is_high_risk:
            return 'decline'
        elif self.chronic_medication or self.diabetes:
            return 'standard_plus'
        else:
            return 'standard'
    
    def __str__(self):
        return f"Health Assessment for {self.policy_holder.full_name}"


class SAFuneralPolicy(models.Model):
    """South African Compliant Funeral Insurance Policy"""
    
    APPLICATION_STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('fica_pending', 'FICA Verification Pending'),
        ('underwriting', 'Underwriting Review'),
        ('approved', 'Approved'),
        ('issued', 'Policy Issued'),
        ('active', 'Policy Active'),
        ('cooling_off', 'Cooling-off Period'),
        ('declined', 'Declined'),
        ('withdrawn', 'Withdrawn'),
        ('lapsed', 'Lapsed'),
    ]
    
    POLICY_STATUS_CHOICES = [
        ('active', 'Active'),
        ('grace_period', 'Grace Period'),
        ('lapsed', 'Lapsed'),
        ('paid_up', 'Paid Up'),
        ('surrendered', 'Surrendered'),
        ('claimed', 'Claim Processed'),
        ('cancelled', 'Cancelled'),
    ]
    
    PREMIUM_FREQUENCY_CHOICES = [
        ('monthly', 'Monthly'),
        ('quarterly', 'Quarterly'),
        ('annually', 'Annually'),
    ]
    
    # Policy Identification
    policy_number = models.CharField(
        max_length=30, 
        unique=True, 
        blank=True,
        help_text='Unique policy number'
    )
    application_number = models.CharField(
        max_length=30, 
        unique=True, 
        blank=True,
        help_text='Application reference number'
    )
    
    # Relationships
    policy_holder = models.ForeignKey(
        SAFuneralPolicyHolder, 
        on_delete=models.CASCADE,
        related_name='funeral_policies'
    )
    policy_type = models.ForeignKey(
        SAFuneralPolicyType, 
        on_delete=models.PROTECT
    )
    
    # Coverage Information
    sum_assured = models.DecimalField(
        max_digits=12, 
        decimal_places=2,
        help_text='Death benefit amount in ZAR'
    )
    monthly_premium = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        help_text='Monthly premium in ZAR'
    )
    premium_frequency = models.CharField(
        max_length=20, 
        choices=PREMIUM_FREQUENCY_CHOICES,
        default='monthly'
    )
    
    # Policy Dates
    application_date = models.DateField()
    risk_commencement_date = models.DateField()
    premium_commencement_date = models.DateField()
    cooling_off_end_date = models.DateField(
        null=True, 
        blank=True,
        help_text='End of 30-day cooling-off period'
    )
    
    # Status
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
    
    # Underwriting
    underwriting_decision = models.CharField(
        max_length=50, 
        blank=True,
        choices=[
            ('standard', 'Standard'),
            ('standard_plus', 'Standard Plus'),
            ('decline', 'Decline'),
        ]
    )
    underwriting_notes = models.TextField(blank=True)
    underwriting_date = models.DateField(null=True, blank=True)
    
    # SA Specific Fields
    fsca_compliant = models.BooleanField(
        default=True,
        help_text='Policy meets FSCA requirements'
    )
    tcf_compliant = models.BooleanField(
        default=True,
        help_text='Policy meets TCF requirements'
    )
    
    # Agent/Broker Information
    agent_code = models.CharField(max_length=20, blank=True)
    agent_name = models.CharField(max_length=100, blank=True)
    broker_code = models.CharField(max_length=20, blank=True)
    commission_rate = models.DecimalField(
        max_digits=5, 
        decimal_places=2, 
        null=True, 
        blank=True,
        help_text='Commission rate as percentage'
    )
    
    # Premium Collection
    first_premium_received = models.BooleanField(default=False)
    first_premium_date = models.DateField(null=True, blank=True)
    next_premium_due = models.DateField()
    
    # Grace Period
    grace_period_days = models.IntegerField(
        default=30,
        help_text='Grace period for premium payments (days)'
    )
    grace_period_start = models.DateField(null=True, blank=True)
    
    # Claim Information
    claim_submitted_date = models.DateField(null=True, blank=True)
    claim_amount = models.DecimalField(
        max_digits=12, 
        decimal_places=2, 
        null=True, 
        blank=True
    )
    claim_status = models.CharField(
        max_length=20,
        blank=True,
        choices=[
            ('submitted', 'Submitted'),
            ('investigating', 'Under Investigation'),
            ('approved', 'Approved'),
            ('paid', 'Paid'),
            ('declined', 'Declined'),
        ]
    )
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL, 
        null=True,
        related_name='created_sa_funeral_policies'
    )
    
    class Meta:
        verbose_name = "SA Funeral Policy"
        verbose_name_plural = "SA Funeral Policies"
        ordering = ['-created_at']
    
    def save(self, *args, **kwargs):
        if not self.policy_number:
            self.policy_number = self.generate_policy_number()
        if not self.application_number:
            self.application_number = self.generate_application_number()
        if not self.cooling_off_end_date and self.risk_commencement_date:
            self.cooling_off_end_date = self.risk_commencement_date + timedelta(days=30)
        super().save(*args, **kwargs)
    
    def generate_policy_number(self):
        """Generate SA policy number"""
        year = timezone.now().year
        count = SAFuneralPolicy.objects.filter(
            policy_type=self.policy_type
        ).count() + 1
        return f"FUN{year}{count:07d}"
    
    def generate_application_number(self):
        """Generate application number"""
        timestamp = timezone.now().strftime("%Y%m%d%H%M%S")
        return f"APP{timestamp}"
    
    @property
    def is_in_cooling_off_period(self):
        """Check if policy is in cooling-off period"""
        if self.cooling_off_end_date:
            return timezone.now().date() <= self.cooling_off_end_date
        return False
    
    @property
    def is_in_waiting_period(self):
        """Check if death benefit is subject to waiting period"""
        if not self.risk_commencement_date:
            return True
        
        months_active = (
            (timezone.now().date() - self.risk_commencement_date).days / 30.44
        )
        return months_active < self.policy_type.natural_death_waiting_months
    
    @property
    def current_death_benefit(self):
        """Calculate current death benefit based on waiting period"""
        if self.is_in_waiting_period and self.policy_type.benefit_type == 'graded':
            # Return total premiums paid during waiting period
            total_premiums = self.calculate_total_premiums_paid()
            return min(total_premiums, self.sum_assured)
        return self.sum_assured
    
    def calculate_total_premiums_paid(self):
        """Calculate total premiums paid to date"""
        if not self.premium_commencement_date:
            return Decimal('0')
        
        months_elapsed = (
            (timezone.now().date() - self.premium_commencement_date).days / 30.44
        )
        return self.monthly_premium * Decimal(str(max(0, int(months_elapsed))))
    
    def __str__(self):
        return f"{self.policy_number} - {self.policy_holder.full_name}"


class SAPaymentMethod(models.Model):
    """South African Payment Methods"""
    
    PAYMENT_TYPE_CHOICES = [
        ('debit_order', 'Debit Order'),
        ('stop_order', 'Stop Order'),
        ('eft', 'Electronic Funds Transfer'),
        ('cash', 'Cash Payment'),
        ('mobile_money', 'Mobile Money'),
        ('debit_card', 'Debit Card'),
    ]
    
    BANK_CHOICES = [
        ('ABSA', 'ABSA Bank'),
        ('FNB', 'First National Bank'),
        ('NEDBANK', 'Nedbank'),
        ('STANDARD', 'Standard Bank'),
        ('CAPITEC', 'Capitec Bank'),
        ('BIDVEST', 'Bidvest Bank'),
        ('INVESTEC', 'Investec Bank'),
        ('DISCOVERY', 'Discovery Bank'),
        ('TYME', 'TymeBank'),
        ('OTHER', 'Other Bank'),
    ]
    
    ACCOUNT_TYPE_CHOICES = [
        ('current', 'Current Account'),
        ('savings', 'Savings Account'),
        ('transmission', 'Transmission Account'),
    ]
    
    policy = models.ForeignKey(
        SAFuneralPolicy,
        on_delete=models.CASCADE,
        related_name='payment_methods'
    )
    
    # Payment Method Details
    payment_type = models.CharField(
        max_length=20,
        choices=PAYMENT_TYPE_CHOICES
    )
    is_primary = models.BooleanField(
        default=True,
        help_text='Primary payment method for this policy'
    )
    
    # Bank Account Details
    bank_name = models.CharField(
        max_length=20,
        choices=BANK_CHOICES,
        blank=True
    )
    account_holder_name = models.CharField(
        max_length=100,
        blank=True
    )
    account_number = models.CharField(
        max_length=20,
        blank=True,
        help_text='Encrypted account number'
    )
    branch_code = models.CharField(
        max_length=6,
        blank=True,
        validators=[RegexValidator(r'^\d{6}$')],
        help_text='6-digit branch code'
    )
    account_type = models.CharField(
        max_length=20,
        choices=ACCOUNT_TYPE_CHOICES,
        blank=True
    )
    
    # Debit Order Specific
    debit_order_day = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(28)],
        null=True,
        blank=True,
        help_text='Day of month for debit order (1-28)'
    )
    debicheck_mandate_reference = models.CharField(
        max_length=50,
        blank=True,
        help_text='DebiCheck mandate reference'
    )
    
    # Cash Payment Details
    cash_collection_point = models.CharField(
        max_length=100,
        blank=True,
        help_text='Where cash payments are collected'
    )
    
    # Status and Dates
    active = models.BooleanField(default=True)
    setup_date = models.DateField()
    last_successful_payment = models.DateField(null=True, blank=True)
    failure_count = models.IntegerField(
        default=0,
        help_text='Number of consecutive payment failures'
    )
    
    # Authorization
    authorization_date = models.DateTimeField()
    mandate_reference = models.CharField(
        max_length=50,
        blank=True,
        help_text='Payment mandate reference'
    )
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "SA Payment Method"
        verbose_name_plural = "SA Payment Methods"
        unique_together = ('policy', 'is_primary')
    
    def __str__(self):
        return f"{self.get_payment_type_display()} for {self.policy.policy_number}"


class SAFuneralBeneficiary(models.Model):
    """South African Funeral Policy Beneficiaries"""
    
    BENEFICIARY_TYPE_CHOICES = [
        ('primary', 'Primary Beneficiary'),
        ('contingent', 'Contingent Beneficiary'),
    ]
    
    RELATIONSHIP_CHOICES = [
        ('spouse', 'Spouse'),
        ('child', 'Child'),
        ('parent', 'Parent'),
        ('sibling', 'Sibling'),
        ('grandchild', 'Grandchild'),
        ('grandparent', 'Grandparent'),
        ('partner', 'Life Partner'),
        ('friend', 'Friend'),
        ('estate', 'Estate'),
        ('trust', 'Trust'),
        ('other', 'Other'),
    ]
    
    policy = models.ForeignKey(
        SAFuneralPolicy,
        on_delete=models.CASCADE,
        related_name='beneficiaries'
    )
    
    # Beneficiary Information
    beneficiary_type = models.CharField(
        max_length=20,
        choices=BENEFICIARY_TYPE_CHOICES,
        default='primary'
    )
    
    # Personal Details
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    sa_id_number = models.CharField(
        max_length=13,
        validators=[validate_sa_id_number],
        help_text='13-digit South African ID number'
    )
    date_of_birth = models.DateField()
    
    # Relationship and Share
    relationship = models.CharField(
        max_length=20,
        choices=RELATIONSHIP_CHOICES
    )
    percentage_share = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        validators=[
            MinValueValidator(Decimal('0.01')),
            MaxValueValidator(Decimal('100.00'))
        ],
        help_text='Percentage share of death benefit'
    )
    
    # Contact Information
    mobile_number = models.CharField(
        max_length=15,
        validators=[RegexValidator(r'^(\+27|0)[6-8][0-9]{8}$')]
    )
    email = models.EmailField(blank=True)
    
    # Address Information
    address_line1 = models.CharField(max_length=100)
    address_line2 = models.CharField(max_length=100, blank=True)
    suburb = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    province = models.CharField(
        max_length=3,
        choices=SAFuneralPolicyHolder.SA_PROVINCES
    )
    postal_code = models.CharField(
        max_length=4,
        validators=[RegexValidator(r'^\d{4}$')]
    )
    
    # Banking Details (for claim payments)
    bank_name = models.CharField(
        max_length=20,
        choices=SAPaymentMethod.BANK_CHOICES,
        blank=True
    )
    account_number = models.CharField(
        max_length=20,
        blank=True,
        help_text='Encrypted account number'
    )
    branch_code = models.CharField(
        max_length=6,
        blank=True,
        validators=[RegexValidator(r'^\d{6}$')]
    )
    
    # Status
    active = models.BooleanField(default=True)
    verified = models.BooleanField(
        default=False,
        help_text='Beneficiary details verified'
    )
    verification_date = models.DateField(null=True, blank=True)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "SA Funeral Beneficiary"
        verbose_name_plural = "SA Funeral Beneficiaries"
        ordering = ['beneficiary_type', '-percentage_share']
    
    def save(self, *args, **kwargs):
        # Extract date of birth from SA ID number
        if self.sa_id_number and len(self.sa_id_number) == 13:
            year = int(self.sa_id_number[:2])
            current_year = timezone.now().year % 100
            if year <= current_year:
                year += 2000
            else:
                year += 1900
            
            month = int(self.sa_id_number[2:4])
            day = int(self.sa_id_number[4:6])
            
            try:
                self.date_of_birth = datetime(year, month, day).date()
            except ValueError:
                pass
        
        super().save(*args, **kwargs)
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"
    
    @property
    def benefit_amount(self):
        """Calculate benefit amount based on percentage"""
        return self.policy.current_death_benefit * (self.percentage_share / Decimal('100'))
    
    def __str__(self):
        return f"{self.full_name} ({self.percentage_share}% {self.beneficiary_type})"