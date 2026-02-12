# Very small stub for routing logic. Replace with real AI model integration.
from departments.models import Department
from django.contrib.auth import get_user_model

User = get_user_model()

def route_complaint(complaint):
    """Analyze complaint text/media to determine department and authority.
    This stub simply picks a department based on keywords in description.
    Returns (department_instance or None, authority_user or None)
    """
    text = (complaint.description or '').lower()
    dept = None
    if 'road' in text or 'pothole' in text:
        dept = Department.objects.filter(name__icontains='roads').first()
    elif 'hospital' in text:
        dept = Department.objects.filter(name__icontains='hospital').first()
    elif 'sanitation' in text or 'garbage' in text:
        dept = Department.objects.filter(name__icontains='sanitation').first()
    else:
        dept = Department.objects.first()

    authority = None
    if dept:
        authority = dept.assigned_authorities.first()
    return dept, authority
