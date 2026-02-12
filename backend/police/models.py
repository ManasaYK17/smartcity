from django.db import models

class PoliceStation(models.Model):
    name = models.CharField(max_length=200)
    latitude = models.DecimalField(max_digits=9, decimal_places=6)
    longitude = models.DecimalField(max_digits=9, decimal_places=6)
    email = models.EmailField(blank=True, null=True)
    jurisdiction = models.CharField(max_length=255, blank=True)  # e.g., "Chikmagalur"

    def __str__(self):
        return self.name


class ViolenceAlert(models.Model):
    police_station = models.ForeignKey(PoliceStation, on_delete=models.SET_NULL, null=True, blank=True, related_name='alerts')
    video_file = models.FileField(upload_to='violence_alerts/', blank=True, null=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    confidence = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)
    notified = models.BooleanField(default=False)
    location_name = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"Alert #{self.id} ({self.confidence})"
