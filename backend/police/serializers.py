from rest_framework import serializers
from .models import PoliceStation

class PoliceStationSerializer(serializers.ModelSerializer):
    class Meta:
        model = PoliceStation
        fields = ('id','name','latitude','longitude','email')


class ViolenceAlertSerializer(serializers.ModelSerializer):
    police_station = PoliceStationSerializer(read_only=True)

    class Meta:
        model = __import__('police').models.ViolenceAlert
        fields = ('id','police_station','video_file','latitude','longitude','confidence','created_at','notified')
