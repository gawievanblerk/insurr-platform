from django.contrib import admin
from .models import ReportTemplate, GeneratedReport


@admin.register(ReportTemplate)
class ReportTemplateAdmin(admin.ModelAdmin):
    list_display = ('name', 'report_type', 'active', 'created_by', 'created_at')
    list_filter = ('report_type', 'active', 'created_at')
    search_fields = ('name', 'description')


@admin.register(GeneratedReport)
class GeneratedReportAdmin(admin.ModelAdmin):
    list_display = ('title', 'template', 'status', 'generated_by', 'generated_at')
    list_filter = ('status', 'generated_at')
    readonly_fields = ('generated_at', 'expires_at')