from django.db import models
from django.contrib.auth.models import User
from decimal import Decimal
from datetime import datetime


class ReportTemplate(models.Model):
    """Pre-defined report templates"""
    
    REPORT_TYPES = [
        ('financial', 'Financial Report'),
        ('claims', 'Claims Report'),
        ('policy', 'Policy Report'),
        ('customer', 'Customer Report'),
        ('operational', 'Operational Report'),
    ]
    
    name = models.CharField(max_length=100)
    report_type = models.CharField(max_length=20, choices=REPORT_TYPES)
    description = models.TextField()
    query_template = models.TextField(help_text="SQL query template")
    parameters = models.JSONField(default=dict, help_text="Report parameters")
    active = models.BooleanField(default=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Report Template"
        verbose_name_plural = "Report Templates"
    
    def __str__(self):
        return self.name


class GeneratedReport(models.Model):
    """Generated report instances"""
    
    STATUS_CHOICES = [
        ('generating', 'Generating'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ]
    
    template = models.ForeignKey(ReportTemplate, on_delete=models.CASCADE, related_name='generated_reports')
    title = models.CharField(max_length=200)
    parameters_used = models.JSONField(default=dict)
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='generating')
    file_path = models.CharField(max_length=500, blank=True)
    error_message = models.TextField(blank=True)
    
    generated_by = models.ForeignKey(User, on_delete=models.CASCADE)
    generated_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    
    class Meta:
        verbose_name = "Generated Report"
        verbose_name_plural = "Generated Reports"
        ordering = ['-generated_at']
    
    def __str__(self):
        return f"{self.title} ({self.generated_at.strftime('%Y-%m-%d')})"