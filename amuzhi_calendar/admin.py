from django.contrib import admin
# HIDDEN - Remove big block not needed - uncomment if you need admin for Amuzhi
# from .models import AmuzhiMonth, AmuzhiTide, AmuzhiYear, MarketDay
# admin.site.register(AmuzhiMonth)
# admin.site.register(AmuzhiTide)
# admin.site.register(AmuzhiYear)
# admin.site.register(MarketDay)
# All Amuzhi now public via /amuzhi/ - no admin block needed

from .models import AmuzhiCertificate

@admin.register(AmuzhiCertificate)
class AmuzhiCertificateAdmin(admin.ModelAdmin):
    list_display = ('certificate_id', 'full_name', 'birth_date', 'market_day', 'igbo_month_name', 'amount_ngn', 'is_paid', 'created_at')
    list_filter = ('is_paid', 'market_day', 'gender')
    search_fields = ('certificate_id', 'full_name', 'email', 'paystack_reference')
    readonly_fields = ('certificate_id', 'paystack_reference', 'created_at')
