from django.db import models
from django.conf import settings

class Department(models.Model):
    name = models.CharField(max_length=100)
    official_email = models.EmailField(blank=True, null=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name
