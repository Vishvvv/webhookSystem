from django.contrib import admin
from .models import Integration

@admin.register(Integration)
class IntegrationAdmin(admin.ModelAdmin):
    list_display = ("name", "api_key", "target_url", "created_at")
    search_fields = ("name", "api_key")
