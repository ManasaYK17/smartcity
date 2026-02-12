from django.urls import path
from . import views

urlpatterns = [
    path('stations/', views.PoliceStationListCreate.as_view()),
    path('violence-alerts/', views.ViolenceAlertList.as_view()),
]
