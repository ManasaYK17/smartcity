from rest_framework import serializers
from .models import Complaint
from departments.serializers import DepartmentSerializer
from accounts.serializers import UserSerializer


class ComplaintSerializer(serializers.ModelSerializer):
    department = DepartmentSerializer(read_only=True)
    user = UserSerializer(read_only=True)
    assigned_to = UserSerializer(read_only=True)
    media_url = serializers.SerializerMethodField()
    before_media_url = serializers.SerializerMethodField()
    after_media_url = serializers.SerializerMethodField()

    class Meta:
        model = Complaint
        fields = (
            'id', 'user', 'department', 'title', 'description', 'media', 'media_url', 'before_media', 'before_media_url', 'after_media', 'after_media_url', 'latitude', 'longitude', 'location_name', 'status', 'assigned_to', 'created_at', 'updated_at', 'timeline_notes', 'deadline', 'ai_routed'
        )
        read_only_fields = ('user', 'status', 'created_at', 'updated_at', 'ai_routed')

    def _build_url(self, file_field):
        request = self.context.get('request') if hasattr(self, 'context') else None
        if not file_field:
            return None
        try:
            url = file_field.url
        except Exception:
            return None
        if request:
            return request.build_absolute_uri(url)
        return url

    def get_media_url(self, obj):
        return self._build_url(obj.media)

    def get_before_media_url(self, obj):
        return self._build_url(obj.before_media)

    def get_after_media_url(self, obj):
        return self._build_url(obj.after_media)


class ComplaintCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Complaint
        fields = ('department', 'title', 'description', 'media', 'latitude', 'longitude', 'location_name')
