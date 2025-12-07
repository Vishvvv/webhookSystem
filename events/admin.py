from django.contrib import admin
from .models import Event, Attempt

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("id", "integration", "status", "created_at")
    list_filter = ("status", "integration")
    search_fields = ("id", "integration__name")
    readonly_fields = ("id", "created_at")
    ordering = ("-created_at",)

@admin.register(Attempt)
class AttemptAdmin(admin.ModelAdmin):
    list_display = ("id", "event", "status", "created_at")
    list_filter = ("status",)
    search_fields = ("event__id", "status")
    readonly_fields = ("created_at",)
    ordering = ("-created_at",)
