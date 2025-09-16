from django.db import models
from django.contrib.auth.models import User
from apps.policies.models import Policy
from decimal import Decimal
import uuid
from datetime import datetime, timedelta


class PaymentMethod(models.Model):
    """Payment methods available to customers"""
    
    METHOD_TYPES = [
        ('credit_card', 'Credit Card'),
        ('debit_card', 'Debit Card'),
        ('bank_transfer', 'Bank Transfer'),
        ('debit_order', 'Debit Order'),
        ('paypal', 'PayPal'),
        ('crypto', 'Cryptocurrency'),
    ]
    
    name = models.CharField(max_length=50)
    method_type = models.CharField(max_length=20, choices=METHOD_TYPES)
    description = models.TextField(blank=True)
    processing_fee_percentage = models.DecimalField(max_digits=5, decimal_places=4, default=0.0000)
    processing_fee_fixed = models.DecimalField(max_digits=8, decimal_places=2, default=0.00)
    min_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    max_amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Payment Method"
        verbose_name_plural = "Payment Methods"
    
    def calculate_processing_fee(self, amount):
        """Calculate processing fee for given amount"""
        percentage_fee = amount * (self.processing_fee_percentage / 100)
        return percentage_fee + self.processing_fee_fixed
    
    def __str__(self):
        return self.name


class Transaction(models.Model):
    """Financial transactions for premium payments"""
    
    TRANSACTION_TYPES = [
        ('premium_payment', 'Premium Payment'),
        ('claim_payout', 'Claim Payout'),
        ('refund', 'Refund'),
        ('fee', 'Processing Fee'),
        ('adjustment', 'Adjustment'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('cancelled', 'Cancelled'),
        ('refunded', 'Refunded'),
    ]
    
    transaction_id = models.CharField(max_length=50, unique=True, blank=True)
    policy = models.ForeignKey(Policy, on_delete=models.CASCADE, related_name='transactions')
    payment_method = models.ForeignKey(PaymentMethod, on_delete=models.PROTECT)
    
    # Transaction details
    transaction_type = models.CharField(max_length=20, choices=TRANSACTION_TYPES)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    currency = models.CharField(max_length=3, default='ZAR')
    processing_fee = models.DecimalField(max_digits=8, decimal_places=2, default=0.00)
    net_amount = models.DecimalField(max_digits=12, decimal_places=2)
    
    # Status and processing
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    gateway_reference = models.CharField(max_length=100, blank=True)
    gateway_response = models.JSONField(default=dict, blank=True)
    
    # Dates
    created_at = models.DateTimeField(auto_now_add=True)
    processed_at = models.DateTimeField(null=True, blank=True)
    due_date = models.DateField(null=True, blank=True)
    
    # Additional info
    description = models.CharField(max_length=255)
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    
    class Meta:
        verbose_name = "Transaction"
        verbose_name_plural = "Transactions"
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['policy', 'created_at']),
            models.Index(fields=['status', 'created_at']),
            models.Index(fields=['transaction_type', 'created_at']),
        ]
    
    def save(self, *args, **kwargs):
        if not self.transaction_id:
            self.transaction_id = self.generate_transaction_id()
        
        # Calculate net amount if not set
        if not self.net_amount:
            if not self.processing_fee:
                self.processing_fee = self.payment_method.calculate_processing_fee(self.amount)
            self.net_amount = self.amount - self.processing_fee
        
        super().save(*args, **kwargs)
    
    def generate_transaction_id(self):
        """Generate unique transaction ID"""
        year = datetime.now().year
        count = Transaction.objects.filter(created_at__year=year).count() + 1
        return f"TXN{year}{count:010d}"
    
    @property
    def is_overdue(self):
        """Check if payment is overdue"""
        if self.due_date and self.status in ['pending', 'processing']:
            return datetime.now().date() > self.due_date
        return False
    
    def __str__(self):
        return f"{self.transaction_id} - R{self.amount} ({self.get_status_display()})"


class RecurringPayment(models.Model):
    """Recurring payment schedules for policies"""
    
    FREQUENCY_CHOICES = [
        ('monthly', 'Monthly'),
        ('quarterly', 'Quarterly'),
        ('semi_annual', 'Semi-Annual'),
        ('annual', 'Annual'),
    ]
    
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('paused', 'Paused'),
        ('cancelled', 'Cancelled'),
        ('expired', 'Expired'),
    ]
    
    policy = models.ForeignKey(Policy, on_delete=models.CASCADE, related_name='recurring_payments')
    payment_method = models.ForeignKey(PaymentMethod, on_delete=models.PROTECT)
    
    # Schedule details
    frequency = models.CharField(max_length=20, choices=FREQUENCY_CHOICES)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    next_payment_date = models.DateField()
    
    # Status and dates
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    created_at = models.DateTimeField(auto_now_add=True)
    last_payment_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    
    # Failure handling
    failed_attempts = models.PositiveIntegerField(default=0)
    max_failed_attempts = models.PositiveIntegerField(default=3)
    
    class Meta:
        verbose_name = "Recurring Payment"
        verbose_name_plural = "Recurring Payments"
        ordering = ['next_payment_date']
    
    @property
    def is_due(self):
        """Check if payment is due"""
        return self.status == 'active' and self.next_payment_date <= datetime.now().date()
    
    def calculate_next_payment_date(self):
        """Calculate next payment date based on frequency"""
        if not self.last_payment_date:
            return self.next_payment_date
        
        frequency_days = {
            'monthly': 30,
            'quarterly': 90,
            'semi_annual': 180,
            'annual': 365,
        }
        
        days = frequency_days.get(self.frequency, 30)
        return self.last_payment_date + timedelta(days=days)
    
    def __str__(self):
        return f"{self.policy.policy_number} - {self.get_frequency_display()} R{self.amount}"


class PaymentHistory(models.Model):
    """Historical record of all payments made"""
    
    transaction = models.OneToOneField(Transaction, on_delete=models.CASCADE, related_name='payment_history')
    
    # Payment details at time of transaction
    payment_date = models.DateTimeField()
    amount_paid = models.DecimalField(max_digits=12, decimal_places=2)
    payment_method_used = models.CharField(max_length=100)
    
    # Receipt information
    receipt_number = models.CharField(max_length=50, unique=True, blank=True)
    receipt_generated = models.BooleanField(default=False)
    receipt_sent = models.BooleanField(default=False)
    
    # Policy status after payment
    policy_status_after_payment = models.CharField(max_length=50)
    next_premium_due_after_payment = models.DateField()
    
    class Meta:
        verbose_name = "Payment History"
        verbose_name_plural = "Payment Histories"
        ordering = ['-payment_date']
    
    def save(self, *args, **kwargs):
        if not self.receipt_number:
            self.receipt_number = self.generate_receipt_number()
        super().save(*args, **kwargs)
    
    def generate_receipt_number(self):
        """Generate unique receipt number"""
        year = datetime.now().year
        count = PaymentHistory.objects.filter(payment_date__year=year).count() + 1
        return f"RCP{year}{count:08d}"
    
    def __str__(self):
        return f"Receipt {self.receipt_number} - R{self.amount_paid}"


class PaymentGateway(models.Model):
    """Payment gateway configurations"""
    
    GATEWAY_TYPES = [
        ('paygate', 'PayGate'),
        ('payfast', 'PayFast'),
        ('stripe', 'Stripe'),
        ('paypal', 'PayPal'),
        ('ozow', 'Ozow'),
    ]
    
    name = models.CharField(max_length=50)
    gateway_type = models.CharField(max_length=20, choices=GATEWAY_TYPES)
    
    # Configuration
    api_endpoint = models.URLField()
    merchant_id = models.CharField(max_length=100)
    merchant_key = models.CharField(max_length=255)
    test_mode = models.BooleanField(default=True)
    
    # Settings
    supported_currencies = models.CharField(max_length=100, default='ZAR')
    min_amount = models.DecimalField(max_digits=10, decimal_places=2, default=1.00)
    max_amount = models.DecimalField(max_digits=10, decimal_places=2, default=50000.00)
    
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Payment Gateway"
        verbose_name_plural = "Payment Gateways"
    
    def __str__(self):
        mode = "TEST" if self.test_mode else "LIVE"
        return f"{self.name} ({mode})"