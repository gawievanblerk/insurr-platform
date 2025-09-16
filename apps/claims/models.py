from django.db import models
from django.contrib.auth.models import User
from apps.policies.models import Policy
from decimal import Decimal
import uuid
from datetime import datetime


class ClaimType(models.Model):
    """Types of insurance claims"""
    
    name = models.CharField(max_length=100)
    description = models.TextField()
    required_documents = models.TextField(help_text="Comma-separated list of required documents")
    typical_processing_days = models.IntegerField(default=30)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Claim Type"
        verbose_name_plural = "Claim Types"
    
    def __str__(self):
        return self.name


class Claim(models.Model):
    """Insurance claims submitted by policy holders"""
    
    STATUS_CHOICES = [
        ('submitted', 'Submitted'),
        ('under_review', 'Under Review'),
        ('investigation', 'Under Investigation'),
        ('additional_info_required', 'Additional Information Required'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('settled', 'Settled'),
        ('closed', 'Closed'),
    ]
    
    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('normal', 'Normal'),
        ('high', 'High'),
        ('urgent', 'Urgent'),
    ]
    
    claim_number = models.CharField(max_length=30, unique=True, blank=True)
    policy = models.ForeignKey(Policy, on_delete=models.CASCADE, related_name='claims')
    claim_type = models.ForeignKey(ClaimType, on_delete=models.PROTECT)
    
    # Claim details
    incident_date = models.DateField()
    incident_location = models.CharField(max_length=255)
    incident_description = models.TextField()
    claimed_amount = models.DecimalField(max_digits=12, decimal_places=2)
    approved_amount = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    
    # Status and workflow
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='submitted')
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='normal')
    
    # Assignment and processing
    assigned_adjuster = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='assigned_claims', limit_choices_to={'is_staff': True}
    )
    
    # Dates
    submitted_date = models.DateTimeField(auto_now_add=True)
    last_updated = models.DateTimeField(auto_now=True)
    target_resolution_date = models.DateField(null=True, blank=True)
    resolved_date = models.DateTimeField(null=True, blank=True)
    
    # Additional info
    adjuster_notes = models.TextField(blank=True)
    rejection_reason = models.TextField(blank=True)
    
    class Meta:
        verbose_name = "Claim"
        verbose_name_plural = "Claims"
        ordering = ['-submitted_date']
    
    def save(self, *args, **kwargs):
        if not self.claim_number:
            self.claim_number = self.generate_claim_number()
        if not self.target_resolution_date and self.claim_type:
            from datetime import timedelta
            self.target_resolution_date = (
                self.submitted_date.date() + 
                timedelta(days=self.claim_type.typical_processing_days)
            )
        super().save(*args, **kwargs)
    
    def generate_claim_number(self):
        """Generate unique claim number"""
        year = datetime.now().year
        count = Claim.objects.filter(submitted_date__year=year).count() + 1
        return f"CLM{year}{count:08d}"
    
    @property
    def days_since_submitted(self):
        """Days since claim was submitted"""
        return (datetime.now().date() - self.submitted_date.date()).days
    
    @property
    def days_until_target_resolution(self):
        """Days until target resolution date"""
        if self.target_resolution_date:
            return (self.target_resolution_date - datetime.now().date()).days
        return None
    
    @property
    def is_overdue(self):
        """Check if claim is overdue for resolution"""
        if self.target_resolution_date and self.status not in ['settled', 'closed']:
            return datetime.now().date() > self.target_resolution_date
        return False
    
    def __str__(self):
        return f"{self.claim_number} - {self.policy.policy_holder.full_name}"


class ClaimStatusHistory(models.Model):
    """Track status changes for claims"""
    
    claim = models.ForeignKey(Claim, on_delete=models.CASCADE, related_name='status_history')
    old_status = models.CharField(max_length=30)
    new_status = models.CharField(max_length=30)
    changed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    change_reason = models.TextField(blank=True)
    changed_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Claim Status History"
        verbose_name_plural = "Claim Status Histories"
        ordering = ['-changed_at']
    
    def __str__(self):
        return f"{self.claim.claim_number}: {self.old_status} → {self.new_status}"


class ClaimAssessment(models.Model):
    """Assessment details for claims"""
    
    ASSESSMENT_OUTCOME_CHOICES = [
        ('recommend_approve', 'Recommend Approval'),
        ('recommend_partial', 'Recommend Partial Payment'),
        ('recommend_reject', 'Recommend Rejection'),
        ('requires_investigation', 'Requires Further Investigation'),
    ]
    
    claim = models.OneToOneField(Claim, on_delete=models.CASCADE, related_name='assessment')
    assessor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='assessments')
    
    # Assessment details
    assessment_date = models.DateTimeField(auto_now_add=True)
    site_inspection_required = models.BooleanField(default=False)
    site_inspection_date = models.DateField(null=True, blank=True)
    
    # Findings
    liability_assessment = models.TextField()
    damage_assessment = models.TextField()
    recommended_amount = models.DecimalField(max_digits=12, decimal_places=2)
    assessment_outcome = models.CharField(max_length=30, choices=ASSESSMENT_OUTCOME_CHOICES)
    
    # Documentation
    assessment_report = models.TextField()
    additional_requirements = models.TextField(blank=True)
    
    class Meta:
        verbose_name = "Claim Assessment"
        verbose_name_plural = "Claim Assessments"
    
    def __str__(self):
        return f"Assessment for {self.claim.claim_number}"


class ClaimPayment(models.Model):
    """Payment records for settled claims"""
    
    PAYMENT_STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('paid', 'Paid'),
        ('failed', 'Failed'),
        ('cancelled', 'Cancelled'),
    ]
    
    PAYMENT_METHOD_CHOICES = [
        ('bank_transfer', 'Bank Transfer'),
        ('cheque', 'Cheque'),
        ('electronic', 'Electronic Transfer'),
    ]
    
    claim = models.ForeignKey(Claim, on_delete=models.CASCADE, related_name='payments')
    payment_reference = models.CharField(max_length=50, unique=True, blank=True)
    
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHOD_CHOICES)
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS_CHOICES, default='pending')
    
    # Banking details
    beneficiary_name = models.CharField(max_length=200)
    bank_name = models.CharField(max_length=100, blank=True)
    account_number = models.CharField(max_length=20, blank=True)
    branch_code = models.CharField(max_length=10, blank=True)
    
    # Dates
    payment_date = models.DateTimeField(auto_now_add=True)
    processed_date = models.DateTimeField(null=True, blank=True)
    
    # Processing info
    processed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    processing_notes = models.TextField(blank=True)
    
    class Meta:
        verbose_name = "Claim Payment"
        verbose_name_plural = "Claim Payments"
        ordering = ['-payment_date']
    
    def save(self, *args, **kwargs):
        if not self.payment_reference:
            self.payment_reference = self.generate_payment_reference()
        super().save(*args, **kwargs)
    
    def generate_payment_reference(self):
        """Generate unique payment reference"""
        year = datetime.now().year
        count = ClaimPayment.objects.filter(payment_date__year=year).count() + 1
        return f"PAY{year}{count:08d}"
    
    def __str__(self):
        return f"Payment {self.payment_reference} - R{self.amount}"