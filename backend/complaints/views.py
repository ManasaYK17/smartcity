from rest_framework import generics, permissions, status
from rest_framework.response import Response
from .models import Complaint
from .serializers import ComplaintSerializer, ComplaintCreateSerializer
from ai_processing import routing
from accounts.permissions import IsAuthority, IsAdmin
from notifications.utils import send_resolution_notification


class PublicComplaintFeed(generics.ListAPIView):
    queryset = Complaint.objects.filter(status__in=['public', 'assigned', 'in_progress']).order_by('-created_at')
    serializer_class = ComplaintSerializer
    permission_classes = [permissions.AllowAny]


class ComplaintCreate(generics.CreateAPIView):
    serializer_class = ComplaintCreateSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        complaint = serializer.save(user=self.request.user)
        # Mock AI routing: assign based on location (e.g., if latitude > 13, assign to roads)
        dept = routing.route_complaint(complaint)
        if dept:
            complaint.department = dept
            complaint.ai_routed = True
            complaint.status = 'assigned'
        complaint.save()


class ComplaintRetrieveUpdate(generics.RetrieveUpdateAPIView):
    queryset = Complaint.objects.all()
    serializer_class = ComplaintSerializer
    permission_classes = [permissions.IsAuthenticated]


class ComplaintAcceptView(generics.GenericAPIView):
    queryset = Complaint.objects.all()
    permission_classes = [permissions.IsAuthenticated, IsAuthority]

    def post(self, request, pk):
        complaint = self.get_object()
        # ensure authority belongs to complaint.department
        user = request.user
        if complaint.department and not complaint.department.assigned_authorities.filter(id=user.id).exists():
            return Response({'error': 'Not authorized for this department'}, status=status.HTTP_403_FORBIDDEN)
        complaint.status = 'in_progress'
        complaint.assigned_to = request.user
        notes = complaint.timeline_notes or []
        notes.append({'action': 'accepted', 'by': request.user.username})
        complaint.timeline_notes = notes
        complaint.save()
        return Response({'status': 'accepted'})


class ComplaintResolveView(generics.GenericAPIView):
    queryset = Complaint.objects.all()
    permission_classes = [permissions.IsAuthenticated, IsAuthority]

    def post(self, request, pk):
        complaint = self.get_object()
        user = request.user
        if complaint.department and not complaint.department.assigned_authorities.filter(id=user.id).exists():
            return Response({'error': 'Not authorized for this department'}, status=status.HTTP_403_FORBIDDEN)

        after = request.FILES.get('after_media')
        if after:
            complaint.after_media = after
            from ai_processing.verification import compare_before_after
            ok = compare_before_after(complaint.before_media.path if complaint.before_media else None, None)
            if ok:
                complaint.status = 'resolved'
                notes = complaint.timeline_notes or []
                notes.append({'action': 'resolved', 'by': request.user.username})
                complaint.timeline_notes = notes
                complaint.save()
                # notify original user
                try:
                    if complaint.user and complaint.user.email:
                        send_resolution_notification(complaint.user.email, complaint)
                except Exception:
                    pass
                return Response({'status': 'resolved'})
        return Response({'error': 'after media required or verification failed'}, status=status.HTTP_400_BAD_REQUEST)


class AuthorityNewComplaintsList(generics.ListAPIView):
    serializer_class = ComplaintSerializer
    permission_classes = [permissions.IsAuthenticated, IsAuthority]

    def get_queryset(self):
        user = self.request.user
        # complaints assigned to user's departments and not yet accepted
        return Complaint.objects.filter(department__in=user.assigned_departments.all(), status__in=['assigned', 'public']).order_by('-created_at')


class AuthorityPendingList(generics.ListAPIView):
    serializer_class = ComplaintSerializer
    permission_classes = [permissions.IsAuthenticated, IsAuthority]

    def get_queryset(self):
        user = self.request.user
        return Complaint.objects.filter(assigned_to=user, status='in_progress').order_by('created_at')
