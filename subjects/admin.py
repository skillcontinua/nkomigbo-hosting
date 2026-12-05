from django.contrib import admin

from .models import MonographOrder

@admin.register(MonographOrder)
class MonographOrderAdmin(admin.ModelAdmin):
    list_display = ('order_id', 'edition_title', 'full_name', 'email', 'amount_ngn', 'is_paid', 'created_at')
    list_filter = ('is_paid', 'subject_slug')
    search_fields = ('order_id', 'full_name', 'email', 'edition_title', 'paystack_reference')
    readonly_fields = ('order_id', 'paystack_reference', 'created_at')
