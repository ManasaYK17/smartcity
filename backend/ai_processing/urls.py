from django.urls import path
from . import views

urlpatterns = [
    path('violence-detect/', views.ViolenceDetectView.as_view(), name='violence-detect'),
]
