from django.contrib import admin
from .models import Complaint


@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'user', 'department', 'status', 'created_at')
    list_filter = ('status', 'department')
    readonly_fields = ('created_at', 'updated_at')
