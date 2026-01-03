from rest_framework import serializers
from .models import Notification


class NotificationSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.name',read_only=True)
    image = serializers.ImageField(source='user.file',read_only=True)

    class Meta:
        model = Notification
        fields = "__all__"
