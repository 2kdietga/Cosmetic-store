from django.contrib import admin

from .models import ContactRequest


@admin.register(ContactRequest)
class ContactRequestAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'phone', 'product', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('full_name', 'phone', 'product__name', 'note')
    list_editable = ('status',)
    readonly_fields = ('created_at', 'updated_at')
# Register your models here.
