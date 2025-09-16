from django.contrib import admin
from .models import NotificationTemplate, Notification


@admin.register(NotificationTemplate)
class NotificationTemplateAdmin(admin.ModelAdmin):
    list_display = ('name', 'notification_type', 'delivery_method', 'active')
    list_filter = ('notification_type', 'delivery_method', 'active')
    search_fields = ('name', 'subject_template')


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('subject', 'recipient', 'delivery_method', 'status', 'created_at')
    list_filter = ('delivery_method', 'status', 'created_at')
    search_fields = ('subject', 'recipient__username', 'recipient__email')
    readonly_fields = ('created_at', 'sent_at', 'read_at')