from django.urls import path
from . import views
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('register/', views.RegisterView.as_view(), name='register'),
    path('me/', views.MeView.as_view(), name='me'),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('admin/create-authority/', views.AdminCreateAuthorityView.as_view(), name='admin-create-authority'),
    path('admin/create-police/', views.AdminCreatePoliceView.as_view(), name='admin-create-police'),
]
