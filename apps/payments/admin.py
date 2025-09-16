from django.contrib import admin
from .models import PaymentMethod, Transaction, RecurringPayment, PaymentHistory, PaymentGateway


@admin.register(PaymentMethod)
class PaymentMethodAdmin(admin.ModelAdmin):
    list_display = ('name', 'method_type', 'processing_fee_percentage', 'active')
    list_filter = ('method_type', 'active')


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('transaction_id', 'policy', 'transaction_type', 'amount', 'status', 'created_at')
    list_filter = ('transaction_type', 'status', 'payment_method', 'created_at')
    search_fields = ('transaction_id', 'policy__policy_number')
    readonly_fields = ('transaction_id', 'processing_fee', 'net_amount')


@admin.register(RecurringPayment)
class RecurringPaymentAdmin(admin.ModelAdmin):
    list_display = ('policy', 'frequency', 'amount', 'next_payment_date', 'status')
    list_filter = ('frequency', 'status')


admin.site.register(PaymentHistory)
admin.site.register(PaymentGateway)