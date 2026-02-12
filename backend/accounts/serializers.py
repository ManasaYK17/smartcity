from rest_framework import serializers
from .models import User
from django.contrib.auth import get_user_model

class UserSerializer(serializers.ModelSerializer):
    department_name = serializers.CharField(source='department.name', read_only=True)
    police_station_name = serializers.CharField(source='police_station.name', read_only=True)
    class Meta:
        model = get_user_model()
        fields = ('id','username','email','role','phone','department','department_name','police_station','police_station_name')

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = get_user_model()
        fields = ('email','password')
    def create(self, validated_data):
        user = get_user_model().objects.create_user(username=validated_data['email'], email=validated_data['email'], password=validated_data['password'])
        return user


class AuthorityCreateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = get_user_model()
        fields = ('username', 'email', 'password', 'phone', 'department')

    def create(self, validated_data):
        user = get_user_model().objects.create_user(username=validated_data['username'], email=validated_data.get('email'), password=validated_data['password'])
        user.role = 'authority'
        user.phone = validated_data.get('phone')
        user.department = validated_data.get('department')
        user.save()
        return user


class PoliceCreateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = get_user_model()
        fields = ('username', 'email', 'password', 'phone', 'police_station')

    def create(self, validated_data):
        user = get_user_model().objects.create_user(username=validated_data['username'], email=validated_data.get('email'), password=validated_data['password'])
        user.role = 'police'
        user.phone = validated_data.get('phone')
        user.police_station = validated_data.get('police_station')
        user.save()
        return user
