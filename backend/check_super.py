import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE','smartcity.settings')
import django
django.setup()
from django.contrib.auth import get_user_model
qs = list(get_user_model().objects.filter(is_superuser=True).values('username','email'))
print(qs)
