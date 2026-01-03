from django.shortcuts import render
from rest_framework.generics import ListAPIView
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .serializers import NotificationSerializer
from .models import Notification

# Create your views here.


class NotificationListApiView(ListAPIView):
    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return (
            Notification.objects.filter(created_for=self.request.user)
            .order_by("-created_at")[:20]
        )
    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)

        # Get unread notifications count
        unread_count = Notification.objects.filter(
            created_for=request.user, read=False
        ).count()

        return Response({
            "unread_count": unread_count,
            "notifications": serializer.data
        })
    


class MarkAllReadNotifications(APIView):
    permission_classes = [IsAuthenticated]
    def post(self,request):
        Notification.objects.filter(
            created_for=request.user,
        ).update(read=True)
        return Response('Updated')
    

class MarkReadNotifications(APIView):
    permission_classes = [IsAuthenticated]
    def post(self,request):
        id = request.data.get('id')
        Notification.objects.filter(
            created_for=request.user,
            id=id
        ).update(read=True)
        return Response('Updated')