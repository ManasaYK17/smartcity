from django.urls import path
from . import views

urlpatterns = [
    path('', views.PublicComplaintFeed.as_view(), name='complaints'),
    path('create/', views.ComplaintCreate.as_view(), name='complaint-create'),
    path('<int:pk>/', views.ComplaintRetrieveUpdate.as_view(), name='complaint-detail'),
    path('<int:pk>/accept/', views.ComplaintAcceptView.as_view(), name='complaint-accept'),
    path('<int:pk>/resolve/', views.ComplaintResolveView.as_view(), name='complaint-resolve'),
    path('authority/new/', views.AuthorityNewComplaintsList.as_view(), name='authority-new'),
    path('authority/pending/', views.AuthorityPendingList.as_view(), name='authority-pending'),
]
