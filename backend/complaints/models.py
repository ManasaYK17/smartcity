from django.db import models
from django.conf import settings
from departments.models import Department

class Complaint(models.Model):
    STATUS_CHOICES = (
        ('public','Public'),
        ('assigned','Assigned'),
        ('in_progress','In Progress'),
        ('resolved','Resolved'),
    )
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='complaints')
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    title = models.CharField(max_length=255, blank=True)
    description = models.TextField(blank=True)
    media = models.FileField(upload_to='complaint_media/', blank=True, null=True)
    before_media = models.FileField(upload_to='complaint_media/before/', blank=True, null=True)
    after_media = models.FileField(upload_to='complaint_media/after/', blank=True, null=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    location_name = models.CharField(max_length=255, blank=True)
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='public')
    assigned_to = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_complaints')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    timeline_notes = models.JSONField(default=list, blank=True)
    deadline = models.DateTimeField(null=True, blank=True)
    ai_routed = models.BooleanField(default=False)

    def __str__(self):
        return f"Complaint #{self.id} - {self.status}"
