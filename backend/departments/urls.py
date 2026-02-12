from django.urls import path
from . import views

urlpatterns = [
    path('', views.DepartmentListCreate.as_view(), name='departments'),
]
