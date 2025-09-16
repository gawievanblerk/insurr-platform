from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from decimal import Decimal
import uuid
from datetime import datetime, timedelta


class PolicyType(models.Model):
    """Insurance policy types available"""
    
    POLICY_CATEGORIES = [
        ('life', 'Life Insurance'),
        ('health', 'Health Insurance'),
        ('auto', 'Auto Insurance'),
        ('home', 'Home Insurance'),
        ('business', 'Business Insurance'),
    ]
    
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=POLICY_CATEGORIES)
    description = models.TextField()
    base_premium_rate = models.DecimalField(max_digits=8, decimal_places=4, default=0.0500)
    minimum_coverage = models.DecimalField(max_digits=12, decimal_places=2, default=10000)
    maximum_coverage = models.DecimalField(max_digits=12, decimal_places=2, default=1000000)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Policy Type"
        verbose_name_plural = "Policy Types"
        ordering = ['category', 'name']
    
    def __str__(self):
        return f"{self.name} ({self.get_category_display()})"


class PolicyHolder(models.Model):
    """Extended user profile for policy holders"""
    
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
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    policy_number = models.CharField(max_length=20, unique=True, blank=True)
    id_number = models.CharField(max_length=20, unique=True)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    marital_status = models.CharField(max_length=20, choices=MARITAL_STATUS_CHOICES)
    phone_number = models.CharField(max_length=15)
    address_line1 = models.CharField(max_length=255)
    address_line2 = models.CharField(max_length=255, blank=True)
    city = models.CharField(max_length=100)
    province = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=10)
    country = models.CharField(max_length=100, default='South Africa')
    occupation = models.CharField(max_length=100)
    annual_income = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Policy Holder"
        verbose_name_plural = "Policy Holders"
    
    def save(self, *args, **kwargs):
        if not self.policy_number:
            self.policy_number = self.generate_policy_number()
        super().save(*args, **kwargs)
    
    def generate_policy_number(self):
        """Generate unique policy number"""
        year = datetime.now().year
        count = PolicyHolder.objects.count() + 1
        return f"INS{year}{count:06d}"
    
    @property
    def age(self):
        """Calculate current age"""
        today = datetime.now().date()
        return today.year - self.date_of_birth.year - (
            (today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day)
        )
    
    @property
    def full_name(self):
        return f"{self.user.first_name} {self.user.last_name}"
    
    def __str__(self):
        return f"{self.policy_number} - {self.full_name}"


class Policy(models.Model):
    """Insurance policies"""
    
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('pending', 'Pending Approval'),
        ('suspended', 'Suspended'),
        ('cancelled', 'Cancelled'),
        ('expired', 'Expired'),
        ('lapsed', 'Lapsed'),
    ]
    
    PAYMENT_FREQUENCY_CHOICES = [
        ('monthly', 'Monthly'),
        ('quarterly', 'Quarterly'),
        ('semi_annual', 'Semi-Annual'),
        ('annual', 'Annual'),
    ]
    
    policy_number = models.CharField(max_length=30, unique=True, blank=True)
    policy_holder = models.ForeignKey(PolicyHolder, on_delete=models.CASCADE, related_name='policies')
    policy_type = models.ForeignKey(PolicyType, on_delete=models.PROTECT)
    
    # Coverage details
    coverage_amount = models.DecimalField(max_digits=12, decimal_places=2)
    premium_amount = models.DecimalField(max_digits=10, decimal_places=2)
    deductible = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    payment_frequency = models.CharField(max_length=20, choices=PAYMENT_FREQUENCY_CHOICES, default='monthly')
    
    # Policy dates
    start_date = models.DateField()
    end_date = models.DateField()
    next_premium_due = models.DateField()
    
    # Status and metadata
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    underwriter_notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='created_policies')
    
    class Meta:
        verbose_name = "Policy"
        verbose_name_plural = "Policies"
        ordering = ['-created_at']
    
    def save(self, *args, **kwargs):
        if not self.policy_number:
            self.policy_number = self.generate_policy_number()
        if not self.premium_amount:
            self.calculate_premium()
        super().save(*args, **kwargs)
    
    def generate_policy_number(self):
        """Generate unique policy number"""
        prefix = self.policy_type.category.upper()[:3]
        year = datetime.now().year
        count = Policy.objects.filter(policy_type=self.policy_type).count() + 1
        return f"{prefix}{year}{count:08d}"
    
    def calculate_premium(self):
        """Calculate premium based on coverage amount, age, and policy type"""
        base_rate = self.policy_type.base_premium_rate
        coverage = self.coverage_amount
        age_factor = Decimal('1') + (Decimal(max(0, self.policy_holder.age - 25)) * Decimal('0.02'))  # 2% increase per year over 25
        
        annual_premium = coverage * base_rate * age_factor
        
        # Apply payment frequency multiplier
        frequency_multipliers = {
            'monthly': Decimal('12.2'),  # Slightly higher for monthly payments
            'quarterly': Decimal('4.1'),
            'semi_annual': Decimal('2.05'),
            'annual': Decimal('1.0'),
        }
        
        multiplier = frequency_multipliers.get(self.payment_frequency, Decimal('1.0'))
        self.premium_amount = annual_premium / multiplier
        
        return self.premium_amount
    
    @property
    def annual_premium(self):
        """Calculate total annual premium"""
        if not self.premium_amount:
            return Decimal('0')
        
        frequency_multipliers = {
            'monthly': Decimal('12'),
            'quarterly': Decimal('4'),
            'semi_annual': Decimal('2'),
            'annual': Decimal('1'),
        }
        multiplier = frequency_multipliers.get(self.payment_frequency, Decimal('1'))
        return self.premium_amount * multiplier
    
    @property
    def is_active(self):
        """Check if policy is currently active"""
        return self.status == 'active' and self.end_date >= datetime.now().date()
    
    @property
    def days_until_expiry(self):
        """Days until policy expires"""
        if self.end_date:
            return (self.end_date - datetime.now().date()).days
        return 0
    
    def __str__(self):
        return f"{self.policy_number} - {self.policy_holder.full_name}"


class PolicyBeneficiary(models.Model):
    """Policy beneficiaries"""
    
    RELATIONSHIP_CHOICES = [
        ('spouse', 'Spouse'),
        ('child', 'Child'),
        ('parent', 'Parent'),
        ('sibling', 'Sibling'),
        ('other', 'Other'),
    ]
    
    policy = models.ForeignKey(Policy, on_delete=models.CASCADE, related_name='beneficiaries')
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    id_number = models.CharField(max_length=20)
    relationship = models.CharField(max_length=20, choices=RELATIONSHIP_CHOICES)
    percentage = models.DecimalField(
        max_digits=5, 
        decimal_places=2,
        validators=[MinValueValidator(0.01), MaxValueValidator(100.00)]
    )
    phone_number = models.CharField(max_length=15)
    email = models.EmailField()
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Policy Beneficiary"
        verbose_name_plural = "Policy Beneficiaries"
        unique_together = ('policy', 'id_number')
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"
    
    @property
    def benefit_amount(self):
        """Calculate benefit amount based on percentage"""
        return self.policy.coverage_amount * (self.percentage / 100)
    
    def __str__(self):
        return f"{self.full_name} ({self.percentage}% of {self.policy.policy_number})"