import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE','smartcity.settings')
import django
django.setup()
from django.contrib.auth import get_user_model
User = get_user_model()
s = User.objects.filter(is_superuser=True).first()
if not s:
    print('no superuser found')
else:
    s.set_password('adminpass')
    s.save()
    print('set password for', s.username)
    from django.test import Client
    c = Client()
    ok = c.login(username=s.username, password='adminpass')
    print('login ok:', ok)
    r = c.get('/admin/')
    print('admin GET status:', r.status_code)
    print('admin content length:', len(r.content))
