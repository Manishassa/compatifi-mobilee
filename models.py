# Create your tests here.
from django.db import models
from account.models import User
import uuid


class Notification(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="notifications"
    )
    created_for = models.ForeignKey(User,on_delete=models.CASCADE,related_name="myNotifications")
    message = models.TextField()
    title = models.CharField(max_length=500, null=True, blank=True)
    link = models.CharField(max_length=500, null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    read = models.BooleanField(default=False)


