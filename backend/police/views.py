from rest_framework import generics, permissions
from rest_framework.response import Response
from .models import PoliceStation, ViolenceAlert
from .serializers import PoliceStationSerializer, ViolenceAlertSerializer


class PoliceStationListCreate(generics.ListCreateAPIView):
    queryset = PoliceStation.objects.all()
    serializer_class = PoliceStationSerializer
    permission_classes = [permissions.IsAdminUser]


class ViolenceAlertList(generics.ListAPIView):
    """List recent alerts for police dashboard. Requires authentication and police role in real system."""
    queryset = ViolenceAlert.objects.all().order_by('-created_at')
    serializer_class = ViolenceAlertSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # In a more advanced implementation, filter by police jurisdiction.
        return super().get_queryset()
